const SHEET_NAME = "Measurements";
const TIMESTAMP_FORMAT = "yyyy-MM-dd HH:mm:ss";


function doPost(e) {
  const lock = LockService.getScriptLock();

  try {
    const payload = JSON.parse(e.postData.contents);

    const properties = PropertiesService.getScriptProperties();
    const apiKey = properties.getProperty("API_KEY");

    // Authenticate request
    if (!apiKey || !payload || payload.api_key !== apiKey) {
      return jsonResponse({
        status: "error",
        message: "Unauthorized"
      });
    }

    const data = payload.data;

    if (!Array.isArray(data) || data.length === 0) {
      return jsonResponse({ status: "error", message: "Expected a non-empty data array" });
    }

    const spreadsheetId = properties.getProperty("SPREADSHEET_ID");
    if (!spreadsheetId) throw new Error("Missing SPREADSHEET_ID script property");
    const spreadsheet = SpreadsheetApp.openById(spreadsheetId);
    const timeZone = spreadsheet.getSpreadsheetTimeZone();
    const rows = data.map(item => measurementRow(item, timeZone));
    if (rows.some(row => row === null)) {
      return jsonResponse({ status: "error", message: "Invalid measurement in data" });
    }
    lock.waitLock(30000);

    const count = writeData(spreadsheet, rows);

    return jsonResponse({
      status: "success",
      rows_written: count
    });

  } catch (error) {
    console.error(error);
    return jsonResponse({
      status: "error",
      message: "Could not process or write measurements"
    });

  } finally {
    if (lock.hasLock()) {
      lock.releaseLock();
    }
  }
}


function measurementRow(item, timeZone) {
  if (!item ||
      !Number.isSafeInteger(item.senzor) || item.senzor < 1 ||
      typeof item.cas !== "string" || !/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$/.test(item.cas) ||
      !Number.isFinite(item.teplota) ||
      !Number.isFinite(item.vlhkost) || item.vlhkost < 0 || item.vlhkost > 100) {
    return null;
  }

  const timestamp = Utilities.parseDate(item.cas, timeZone, TIMESTAMP_FORMAT);
  if (Utilities.formatDate(timestamp, timeZone, TIMESTAMP_FORMAT) !== item.cas) {
    return null;
  }
  return [item.senzor, timestamp, item.teplota, item.vlhkost];
}


function writeData(ss, rows) {
  let sheet = ss.getSheetByName(SHEET_NAME);

  if (!sheet) {
    sheet = ss.insertSheet(SHEET_NAME);
  }

  const headers = [
    "senzor",
    "cas",
    "teplota",
    "vlhkost"
  ];

  // Create header if the sheet is empty
  if (sheet.getLastRow() === 0) {
    sheet.getRange(1, 1, 1, headers.length)
      .setValues([headers])
      .setFontWeight("bold");

    sheet.setFrozenRows(1);
  }

  // Append all measurements in one operation
  const startRow = sheet.getLastRow() + 1;
  const maxRows = sheet.getMaxRows();
  const extraRows = startRow + rows.length - 1 - maxRows;
  if (extraRows > 0) sheet.insertRowsAfter(maxRows, extraRows);

  sheet.getRange(startRow, 1, rows.length, headers.length)
    .setValues(rows);

  // Format timestamp column
  sheet.getRange(startRow, 2, rows.length, 1)
    .setNumberFormat("yyyy-mm-dd hh:mm:ss");

  return rows.length;
}

function jsonResponse(data) {
  return ContentService
    .createTextOutput(JSON.stringify(data))
    .setMimeType(ContentService.MimeType.JSON);
}

