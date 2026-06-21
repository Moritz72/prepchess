from prepchess.routers.moves import moves_router
from prepchess.routers.repertoires import repertoires_router
from prepchess.routers.stats import stats_router
from prepchess.routers.training import training_router

routers = [moves_router, repertoires_router, stats_router, training_router]
