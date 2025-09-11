"""Tests unitaires pour les validateurs."""

import pytest
from datetime import date, time
from fastapi import HTTPException

from validators import (
    validate_time_range,
    validate_date_range,
    validate_request_date,
    validate_working_hours,
    validate_employee_number_format,
    validate_service_code_format
)


class TestTimeValidation:
    """Tests pour la validation des heures."""
    
    def test_valid_time_range(self):
        """Test avec une plage horaire valide."""
        start = time(9, 0)
        end = time(17, 0)
        # Ne doit pas lever d'exception
        validate_time_range(start, end)
    
    def test_invalid_time_range(self):
        """Test avec une plage horaire invalide."""
        start = time(17, 0)
        end = time(9, 0)
        
        with pytest.raises(HTTPException) as exc_info:
            validate_time_range(start, end)
        
        assert exc_info.value.status_code == 400
        assert "postérieure" in exc_info.value.detail
    
    def test_equal_times(self):
        """Test avec des heures égales."""
        start = time(9, 0)
        end = time(9, 0)
        
        with pytest.raises(HTTPException):
            validate_time_range(start, end)


class TestDateValidation:
    """Tests pour la validation des dates."""
    
    def test_valid_date_range(self):
        """Test avec une plage de dates valide."""
        start = date(2024, 1, 1)
        end = date(2024, 1, 31)
        # Ne doit pas lever d'exception
        validate_date_range(start, end)
    
    def test_invalid_date_range(self):
        """Test avec une plage de dates invalide."""
        start = date(2024, 1, 31)
        end = date(2024, 1, 1)
        
        with pytest.raises(HTTPException) as exc_info:
            validate_date_range(start, end)
        
        assert exc_info.value.status_code == 400


class TestWorkingHours:
    """Tests pour la validation des heures de travail."""
    
    def test_valid_working_hours(self):
        """Test avec des heures de travail valides."""
        start = time(9, 0)
        end = time(17, 0)  # 8 heures
        # Ne doit pas lever d'exception
        validate_working_hours(start, end)
    
    def test_excessive_working_hours(self):
        """Test avec des heures de travail excessives."""
        start = time(6, 0)
        end = time(23, 0)  # 17 heures
        
        with pytest.raises(HTTPException) as exc_info:
            validate_working_hours(start, end)
        
        assert exc_info.value.status_code == 400
        assert "12 heures" in exc_info.value.detail
    
    def test_maximum_working_hours(self):
        """Test avec exactement 12 heures de travail."""
        start = time(6, 0)
        end = time(18, 0)  # 12 heures exactement
        # Ne doit pas lever d'exception
        validate_working_hours(start, end)


class TestEmployeeNumberFormat:
    """Tests pour la validation du format du numéro d'employé."""
    
    def test_valid_employee_number(self):
        """Test avec un numéro d'employé valide."""
        validate_employee_number_format("EMP001")
        validate_employee_number_format("123456")
        validate_employee_number_format("ABC")
    
    def test_invalid_employee_number_too_short(self):
        """Test avec un numéro d'employé trop court."""
        with pytest.raises(HTTPException) as exc_info:
            validate_employee_number_format("AB")
        
        assert exc_info.value.status_code == 400
        assert "3 caractères" in exc_info.value.detail
    
    def test_invalid_employee_number_empty(self):
        """Test avec un numéro d'employé vide."""
        with pytest.raises(HTTPException):
            validate_employee_number_format("")


class TestServiceCodeFormat:
    """Tests pour la validation du format du code service."""
    
    def test_valid_service_code(self):
        """Test avec un code service valide."""
        validate_service_code_format("IT001")
        validate_service_code_format("HR")
        validate_service_code_format("ABC123")
    
    def test_invalid_service_code_too_short(self):
        """Test avec un code service trop court."""
        with pytest.raises(HTTPException) as exc_info:
            validate_service_code_format("A")
        
        assert exc_info.value.status_code == 400
        assert "2 caractères" in exc_info.value.detail
    
    def test_invalid_service_code_special_chars(self):
        """Test avec des caractères spéciaux dans le code service."""
        with pytest.raises(HTTPException) as exc_info:
            validate_service_code_format("IT-001")
        
        assert exc_info.value.status_code == 400
        assert "lettres et des chiffres" in exc_info.value.detail
    
    def test_invalid_service_code_empty(self):
        """Test avec un code service vide."""
        with pytest.raises(HTTPException):
            validate_service_code_format("")


class TestRequestDateValidation:
    """Tests pour la validation des dates de demande."""
    
    def test_future_request_date(self):
        """Test avec une date future (valide)."""
        from datetime import date, timedelta
        future_date = date.today() + timedelta(days=1)
        # Ne doit pas lever d'exception
        validate_request_date(future_date)
    
    def test_today_request_date(self):
        """Test avec la date d'aujourd'hui (valide)."""
        today = date.today()
        # Ne doit pas lever d'exception
        validate_request_date(today)
    
    def test_past_request_date(self):
        """Test avec une date passée (invalide)."""
        from datetime import date, timedelta
        past_date = date.today() - timedelta(days=1)
        
        with pytest.raises(HTTPException) as exc_info:
            validate_request_date(past_date)
        
        assert exc_info.value.status_code == 400
        assert "passé" in exc_info.value.detail