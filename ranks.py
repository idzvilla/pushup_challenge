"""
Система рангов для челленджа отжиманий.
Ранги обновляются каждую 1000 отжиманий.
"""

# Словарь рангов: (минимальное_количество, максимальное_количество): "Название ранга"
RANKS = {
    (0, 999): "Залупа цветочная",
    (1000, 1999): "Пыль",
    (2000, 2999): "Перхоть",
    (3000, 3999): "Чепуха",
    (4000, 4999): "Терпила",
    (5000, 5999): "Дюдик",
    (6000, 6999): "Фету",
    (7000, 7999): "Шлепок",
    (8000, 8999): "Тютька",
    (9000, 9999): "Гуманоид",
    (10000, 10999): "Юнец",
    (11000, 11999): "Пумба",
    (12000, 12999): "Активист",
    (13000, 13999): "Чойларик",
    (14000, 14999): "Рахит",
    (15000, 15999): "Девственница",
    (16000, 16999): "Залупачес",
    (17000, 17999): "Выдра",
    (18000, 18999): "Папуас",
    (19000, 19999): "Выживший",
    (20000, float('inf')): "Сын маминой подруги"
}


def get_rank(total_pushups: int) -> str:
    """
    Возвращает название ранга для заданного количества отжиманий.
    
    Args:
        total_pushups: Общее количество отжиманий
        
    Returns:
        Название ранга
    """
    for (min_val, max_val), rank_name in RANKS.items():
        if max_val == float('inf'):
            if total_pushups >= min_val:
                return rank_name
        else:
            if min_val <= total_pushups <= max_val:
                return rank_name
    # Если не найден (не должно произойти), возвращаем последний ранг
    return "Сын маминой подруги"


def get_rank_info(total_pushups: int) -> dict:
    """
    Возвращает информацию о текущем ранге и следующем ранге.
    
    Args:
        total_pushups: Общее количество отжиманий
        
    Returns:
        Словарь с ключами:
        - current_rank: текущий ранг
        - next_rank: следующий ранг (или None если максимальный)
        - pushups_to_next: сколько отжиманий до следующего ранга (или 0 если максимальный)
        - current_rank_min: минимальное количество для текущего ранга
        - current_rank_max: максимальное количество для текущего ранга
    """
    current_rank = get_rank(total_pushups)
    
    # Находим текущий диапазон
    current_min = 0
    current_max = 0
    next_rank = None
    next_rank_min = None
    
    for (min_val, max_val), rank_name in sorted(RANKS.items()):
        # Проверяем попадает ли в текущий диапазон
        in_range = False
        if max_val == float('inf'):
            in_range = total_pushups >= min_val
        else:
            in_range = min_val <= total_pushups <= max_val
        
        if in_range:
            current_min = min_val
            current_max = max_val if max_val != float('inf') else None
            
            # Если это максимальный ранг (с float('inf')), следующего ранга нет
            if max_val == float('inf'):
                next_rank = None
                next_rank_min = None
            else:
                # Ищем следующий ранг
                for (next_min, next_max), next_name in sorted(RANKS.items()):
                    if next_min > max_val:
                        next_rank = next_name
                        next_rank_min = next_min
                        break
            break
    
    # Вычисляем сколько осталось до следующего ранга
    if next_rank_min is not None:
        pushups_to_next = next_rank_min - total_pushups
    else:
        pushups_to_next = 0
    
    return {
        'current_rank': current_rank,
        'next_rank': next_rank,
        'pushups_to_next': pushups_to_next,
        'current_rank_min': current_min,
        'current_rank_max': current_max
    }
