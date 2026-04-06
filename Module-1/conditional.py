#in,not,not in,is,is not
a=7
boss= False
if a>5:
    print('5 er beshi')
    print('koto beshi ke jane')
elif a>3:
    print('middle')
else:
    print('choto')

if boss is True:
    print('Find')
else:
    print('ok')
# nested condition
coin='head'
if boss== True:
    print('tail')
    if coin == 'tail':
        print('batting')
    else:
        print('bowling')
else:
    print('head')