import enum

APPLICATION_NAME = "NewGas Ussd Application"
TESTING_ENVIRONMENT = "testing"
PRODUCTION_ENVIRONMENT = "production"
DEVELOPMENT_ENVIRONMENT = "development"
UAT_ENVIRONMENT = "uat"
ENV_ERROR = "invalid environment: {}"
LOG_HEADER = f"{APPLICATION_NAME} Log"


class SortResultEnum(enum.Enum):
    asc = "asc"
    desc = "desc"
