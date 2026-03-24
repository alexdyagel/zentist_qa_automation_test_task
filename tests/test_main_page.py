"""UI tests for the main page."""


EXPECTED_LINKS_COUNT_ON_MAIN_PAGE = 44
EXPECTED_TITLE = "The Internet"


def test_main_page(main_page):
    """Verify the main page title, banner, and expected links count."""
    main_page.open()
    actual_title = main_page.get_title()
    assert EXPECTED_TITLE in actual_title, (f"Page should have title {EXPECTED_TITLE}. "
                                            f"Got {actual_title} instead")
    assert main_page.has_fork_me_link(), "Page should have ‘Fork me on Github’ element"
    actual_count_of_links = main_page.count_links()
    assert actual_count_of_links == EXPECTED_LINKS_COUNT_ON_MAIN_PAGE, (
        f"Page should have {EXPECTED_LINKS_COUNT_ON_MAIN_PAGE} links on the main page. "
        f"Have {actual_count_of_links} instead")
