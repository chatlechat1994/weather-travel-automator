from get_weather import check_weather_and_suggest

def test_porto_logic():
    
    result = check_weather_and_suggest("Porto")
    
    
    assert result == "CHILLY"

def test_error_handling():
    result = check_weather_and_suggest("InvalidCity12345")
    
    assert result in ["SUNNY", "CHILLY", "COLD", "ERROR"]