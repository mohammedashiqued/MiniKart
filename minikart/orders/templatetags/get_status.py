from django import template

register = template.Library()

@register.simple_tag(name='getstatus')
def getstatus(status):
    status_array=['CONFIRMED','PROCESSED','DELIVERED','REJECTED']
    
    

    return status_array[status-1]

            