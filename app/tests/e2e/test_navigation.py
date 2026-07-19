def test_navigationsss(page, navigateur, homePage, carrieresPage, toutesNosOffresPage):
    # page.goto("/")
    navigateur.ouvertureNavigateur()
    homePage.validerCookies()
    homePage.accederPageCarrieres()
    carrieresPage.accederPageToutesNosOffres()
    toutesNosOffresPage.renseignerBarreDeRecherche()
    toutesNosOffresPage.lancerRecherche()
    toutesNosOffresPage.verifierResultatRecherche()
    