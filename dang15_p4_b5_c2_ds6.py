import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def lcm2(a, b):
    return a * b // math.gcd(a, b)

def lcm3(a, b, c):
    return lcm2(lcm2(a, b), c)

def prime_factors_dict(n):
    d = {}
    p = 2
    temp = n
    while p * p <= temp:
        while temp % p == 0:
            d[p] = d.get(p, 0) + 1
            temp //= p
        p += 1
    if temp > 1:
        d[temp] = d.get(temp, 0) + 1
    return d

def fmt_pf(d):
    parts = []
    for p in sorted(d.keys()):
        e = d[p]
        if e == 1:
            parts.append(str(p))
        else:
            parts.append("%s^{%s}" % (p, e))
    return " \\cdot ".join(parts)

def bt_dang15_p4_b5_c2_ds6(self):
    valid_configs = []
    for d1, d2, d3, p in [(2, 3, 5, 7), (3, 4, 5, 7), (2, 5, 3, 7), (3, 4, 5, 11)]:
        sols = [v for v in range(10, 200) if v % d1 == 1 and v % d2 == 1 and (v + 1) % d3 == 0 and v % p == 0]
        if len(sols) == 1:
            valid_configs.append((d1, d2, d3, p, sols[0]))
    d1, d2, d3, p, ans = random.choice(valid_configs)
    L = lcm2(d1, d2)
    cands = [k * L + 1 for k in range(1, 200 // L + 1) if k * L + 1 < 200 and (k * L + 2) % d3 == 0]
    noidungcauhoi = (
        "Tìm số tự nhiên $x$ nhỏ hơn $200$ thỏa mãn đồng thời các điều kiện: khi chia $x$ cho $%s$ hoặc $%s$ đều dư $1$; khi chia $x$ cho $%s$ thì thiếu $1$ mới chia hết; và $x$ chia hết cho $%s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm $\\text{BCNN}(%s, %s)$ và liệt kê các số $x < 200$ thỏa mãn ba điều kiện chia cho $%s, %s, %s$.\n"
        "\\item Kết hợp điều kiện $x \\vdots %s$ để xác định chính xác số $x$.\n"
        "\\end{enumEX}"
        % (d1, d2, d3, p, d1, d2, d1, d2, d3, p)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $x$ chia $%s$ và $%s$ đều dư $1$ nên $(x - 1) \\in \\text{BC}(%s, %s)$.\\\\"
        "Ta có $\\text{BCNN}(%s, %s) = %s$, suy ra $x - 1$ là bội của $%s$.\\\\"
        "Hơn nữa $(x + 1) \\vdots %s$ và $x < 200$; thử các giá trị $x = %s k + 1 < 200$ ta thu được $x \\in \\{%s\\}$.\n"
        "\\item Kiểm tra tính chia hết cho $%s$ trong các số vừa tìm được, chỉ có duy nhất $x = %s$ thỏa mãn $%s \\vdots %s$.\\\\"
        "Vậy số tự nhiên cần tìm là $x = %s$.\n"
        "\\end{enumEX}"
        % (d1, d2, d1, d2, d1, d2, L, L, d3, L, "; ".join(str(v) for v in cands), p, ans, ans, p, ans)
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
