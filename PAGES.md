# Lokálna kontrola GitHub Pages

Použite Ruby 3.3 a Bundler. Z koreňa repozitára spustite:

```bash
bundle install
JEKYLL_ENV=production bundle exec jekyll build --baseurl /TerraNet-Navody
bundle exec jekyll serve --baseurl /TerraNet-Navody
```

Otvorte <http://localhost:4000/TerraNet-Navody/google_integracia/>. HTML, prílohy a videá nájdete v `_site/`.

Ak máte Docker namiesto Ruby 3.3, z koreňa repozitára môžete spustiť náhľad takto:

```bash
docker run --rm -p 127.0.0.1:4000:4000 -v "$PWD:/site" -w /site \
  -e BUNDLE_PATH=/site/.bundle/gems -e PAGES_REPO_NWO=mlukan/TerraNet-Navody \
  ruby:3.3-bookworm bash -ec \
  'bundle install; bundle exec jekyll serve --host 0.0.0.0 --baseurl /TerraNet-Navody'
```

Pred publikovaním skontrolujte obraz aj zvuk videí v `google_integracia/media/`. Lokálne konfiguračné súbory `.env` a priečinok `google_integracia/app_script_test_data/` nepatria do Gitu ani do výstupu webu.

Workflow **Build GitHub Pages** pri pull requeste aj pri pushi na `main` vyrobí artefakt `terranet-html`. Po kontrole nastavte v **Settings → Pages → Build and deployment** zdroj na **GitHub Actions**. Publikovanie potom spustite ručne cez **Actions → Build GitHub Pages → Run workflow → main**. Ak repozitár ešte používa publikovanie z vetvy, push na publikačnú vetvu môže aktualizovať web aj bez tohto workflow; zdroj vopred skontrolujte.
