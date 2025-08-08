from cpf import CPFValidator, clean_cpf, format_cpf, CPFError

def test_valid_cpf():
    v = CPFValidator("529.982.247-25")
    assert v.is_valid
    assert str(v) == "529.982.247-25"

def test_repeated_digits():
    v = CPFValidator("111.111.111-11")
    assert not v.is_valid
    assert v.error == CPFError.repeat_digits

def test_helpers():
    cleaned = clean_cpf("529.982.247-25")
    assert cleaned == "52998224725"
    assert format_cpf(cleaned) == "529.982.247-25"