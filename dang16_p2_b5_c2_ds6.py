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

def bt_dang16_p2_b5_c2_ds6(self):
    d1, d2 = random.choice([(4, 6), (6, 9), (6, 8), (8, 12), (4, 10), (6, 15)])
    L = lcm2(d1, d2)
    g1, g2 = L // d1, L // d2
    noidungcauhoi = "Bạn Mai cần mua đĩa giấy và cốc giấy chuẩn bị cho một bữa tiệc. Đĩa được đóng gói $%s$ cái mỗi gói, còn cốc được đóng gói $%s$ cái mỗi gói. Cửa hàng chỉ bán nguyên gói mà không bán lẻ. Mai muốn mua số đĩa và số cốc bằng nhau." % (d1, d2)
    list_nb = [
        ("\\True Gọi số đĩa (cũng là số cốc) mỗi loại Mai mua được là $n$, khi đó $n \\in \\text{BC}(%s, %s)$" % (d1, d2),
         "Vì mua nguyên gói nên $n \\vdots %s$ và $n \\vdots %s$, suy ra $n \\in \\text{BC}(%s, %s)$." % (d1, d2, d1, d2)),
        ("Mai có thể mua chính xác $%s$ cái đĩa và $%s$ cái cốc" % (d1 + d2, d1 + d2),
         "Sai vì $%s$ không chia hết cho $%s$ hoặc $%s$." % (d1 + d2, d1, d2))
    ]
    list_th = [
        ("\\True Số lượng đĩa (hoặc cốc) ít nhất khác $0$ Mai phải mua mỗi loại là $%s$ cái" % L,
         "Số lượng ít nhất khác $0$ chính là $\\text{BCNN}(%s, %s) = %s$ cái mỗi loại." % (d1, d2, L)),
        ("Để có số đĩa và số cốc ít nhất, Mai cần mua $%s$ gói đĩa và $%s$ gói cốc" % (g2, g1),
         "Sai vì số gói đĩa là $%s : %s = %s$ gói và số gói cốc là $%s : %s = %s$ gói." % (L, d1, g1, L, d2, g2))
    ]
    list_vd = [
        ("\\True Với phương án mua ít nhất, Mai phải mua tổng cộng $%s$ gói (gồm cả đĩa và cốc)" % (g1 + g2),
         "Mai mua $%s$ gói đĩa và $%s$ gói cốc, tổng cộng là $%s + %s = %s$ gói." % (g1, g2, g1, g2, g1 + g2)),
        ("Nếu Mai muốn mua mỗi loại nhiều hơn $%s$ cái và ít hơn $%s$ cái thì không có cách mua" % (L, 2 * L + 5),
         "Sai vì Mai có thể mua $2 \\cdot %s = %s$ cái mỗi loại (tức $%s$ gói đĩa và $%s$ gói cốc)." % (L, 2 * L, 2 * g1, 2 * g2))
    ]
    list_vdc = [
        ("\\True Nếu Mai mua gấp đôi số lượng tối thiểu mỗi loại thì cần tất cả $%s$ gói đĩa" % (2 * g1),
         "Mua gấp đôi tức là $%s$ cái mỗi loại, cần $%s : %s = %s$ gói đĩa." % (2 * L, 2 * L, d1, 2 * g1)),
        ("Mọi số lượng đĩa $n$ chia hết cho $%s$ đều mua được bằng nguyên số gói đĩa và cốc" % d1,
         "Sai vì $n$ phải chia hết cho cả $%s$ và $%s$, tức là chia hết cho $%s$." % (d1, d2, L))
    ]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
