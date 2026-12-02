'''
A file to define custom filters
'''

def apply_date_filters(
    queryset,
    created_from=None,
    created_to=None,
    updated_from=None,
    updated_to=None,
    priority=None,
    assignee=None,
    sprint=None,
):
    """
    Args:
      queryset (QuerySet): Data to apply the filters to
      created_from (DateTime): (default None) minimum value for the created_at field
      created_to (DateTime): (default None) maximum value for the created_at field
      updated_from (DateTime): (default None) minimum value for the updated_at field
      updated_to (DateTime): (default None) maximumu value for the updated_at field
      priority (str): (default None) priority to match
      assignee (int): (default None) assignee ID to match
      sprint (int): (default None) sprint ID to match
    Applies the passed filters (if they are not None) to the queryset and returns it.
    Output:
      (QuerySet): The original queryset reduced down to the records that satistfy all filters
    """
    if created_from is not None:
        queryset = queryset.filter(created_at__gte = created_from)
    if created_to is not None:
        queryset = queryset.filter(created_at__lte = created_to)
    if updated_from is not None:
        queryset = queryset.filter(updated_at__gte = updated_from)
    if updated_to is not None:
        queryset = queryset.filter(updated_at__lte = updated_to)    
    if priority is not None:
        queryset = queryset.filter(priority = priority)
    if assignee is not None:
        queryset = queryset.filter(assignee = assignee)
    if sprint is not None:
        queryset = queryset.filter(sprint = sprint)
    return queryset
