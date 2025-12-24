import os
import pytest
import time

if __name__ == '__main__':
    pytest.main()
    time.sleep(3)
    os.system('allure generate ./reports/temp -o ./reports/final --clean')