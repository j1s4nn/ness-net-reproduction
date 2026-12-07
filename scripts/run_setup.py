import subprocess, sys

with open('/content/setup.log', 'w') as f:
    p = subprocess.run(['bash', '/content/colab_setup.sh'], stdout=f, stderr=subprocess.STDOUT)

print('exit', p.returncode)
try:
    print(open('/content/setup.log', encoding='utf-8', errors='replace').read()[-6000:])
except Exception as e:
    print('log read failed', e)
sys.exit(p.returncode)
