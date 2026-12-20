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

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang3_p3_b2_c1_ds6(self):
    # Số 5 chữ số: a b c d e, tính tỉ số giá trị chữ số hàng chục nghìn (10000*a) với chữ số hàng nghìn (1000*b)?
    # Không: lấy chữ số hàng trăm (100*a) chia cho chữ số hàng trăm? Hàng nghìn (1000*a) chia hàng nghìn: không cùng hàng.
    # Chọn: số 4 chữ số x a b y: tỉ số giữa giá trị chữ số hàng trăm (100*a) và giá trị chữ số hàng chục (10*b)? -> 10*a/b (có thể > 10).
    # Để tỉ số nằm trong [1,25 ; 9,5] và tối đa 4 ký tự: lấy giá trị chữ số hàng nghìn (1000*a) chia cho giá trị chữ số hàng trăm? 10*a/b vẫn lớn; lấy giá trị chữ số hàng nghìn (1000*a) chia cho giá trị chữ số hàng nghìn? Không, chia cho chữ số hàng trăm của số khác hoặc chọn a < b:
    # Ví dụ trong số 4 chữ số a b c d: tỉ số giữa giá trị chữ số hàng trăm (100*b) và giá trị chữ số hàng nghìn (1000*a) -> b / (10*a) < 1!
    # Hoặc tỉ số giữa giá trị chữ số hàng nghìn (1000*a) và chữ số hàng trăm (100*b) khi a < b và a*10/b <= 9,9!
    # Cụ thể các cặp (a, b) với a < b và 10a/b có dạng gọn (mẫu 2, 4, 5):
    pairs = [
        (1, 4, Decimal('2.5')),
        (1, 8, Decimal('1.25')),
        (2, 5, Decimal('4')),
        (3, 4, Decimal('7.5')),
        (3, 5, Decimal('6')),
        (3, 8, Decimal('3.75')),
        (5, 8, Decimal('6.25')),
        (7, 8, Decimal('8.75')),
    ]
    a, b, ratio = random.choice(pairs)
    c, d = random.sample([v for v in [1, 2, 3, 4, 5, 6, 7, 8, 9] if v != a and v != b], 2)
    num_val = a * 1000 + b * 100 + c * 10 + d
    num_tex = fmt_int_space(num_val)
    ans_str = fmt_num(ratio)

    noidungcauhoi = ('Trong số tự nhiên $%s$, giá trị của chữ số $%s$ gấp bao nhiêu lần giá trị của chữ số $%s$?' % (num_tex, a, b))
    dapan = '\\shortans[0]{$%s$}\n' % ans_str
    loigiai = ('Trong số $%s$, chữ số $%s$ đứng ở hàng nghìn nên có giá trị $%s$, còn chữ số $%s$ đứng ở hàng trăm nên có giá trị $%s$.\\\\Tỉ số giá trị giữa chữ số $%s$ và chữ số $%s$ là: $\\dfrac{%s}{%s} = %s$.' % (num_tex, a, fmt_int_space(a * 1000), b, b * 100, a, b, fmt_int_space(a * 1000), b * 100, ans_str))

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
