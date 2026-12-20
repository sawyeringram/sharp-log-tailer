from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_0ddae2():
    raw = [" cobalt ", "prism\n", "  ", "orbit"]
    assert process_data(raw) == ["cobalt", "prism", "orbit"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
