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
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _fmt_op(s):
    if s.startswith('-'):
        return '(%s)' % s
    return s

def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang4_p2_b2_c7_ds6(self):
    # Dạng 4: Đối chiếu nhân nhẩm và chia nhẩm với 0,1; 0,01 trên cùng một số thập phân âm
    x = -Fraction(random.choice([345, 4125, 528, 6375]), 100)
    m1 = x * Fraction(1, 10)
    m2 = x * Fraction(1, 100)
    d1 = x / Fraction(1, 10)
    d2 = x / Fraction(1, 100)
    sx, sm1, sm2, sd1, sd2 = _fmt_dec(x), _fmt_dec(m1), _fmt_dec(m2), _fmt_dec(d1), _fmt_dec(d2)

    noidungcauhoi = ('Cho số thập phân âm $x = %s$. Xét tính đúng, sai của các khẳng định sau:' % sx)
    l1 = [
        ('\\True Kết quả phép tính $x \\cdot 0,1$ bằng $%s$' % sm1,
         'Đúng. Nhân với $0,1$ là dịch dấu phẩy sang trái $1$ chữ số, được $%s$.' % sm1),
        ('Kết quả phép tính $x \\cdot 0,01$ bằng $%s$' % sm1,
         'Sai. Nhân với $0,01$ phải dịch dấu phẩy sang trái $2$ chữ số, được $%s$.' % sm2)
    ]
    l2 = [
        ('\\True Kết quả phép tính $x : 0,01$ bằng $%s$' % sd2,
         'Đúng. Chia cho $0,01$ là dịch dấu phẩy sang phải $2$ chữ số, được $%s$.' % sd2),
        ('Kết quả phép tính $x : 0,1$ bằng $%s$' % sm1,
         'Sai. Chia cho $0,1$ phải dịch dấu phẩy sang phải $1$ chữ số, được $%s$.' % sd1)
    ]
    l3 = [
        ('\\True Kết quả của $x : 0,1$ bằng đúng kết quả của $x \\cdot 10$' ,
         'Đúng. Chia cho $0,1 = \\dfrac{1}{10}$ chính là nhân với $10$, đều bằng $%s$.' % sd1),
        ('Kết quả của $x \\cdot 0,01$ lớn hơn kết quả của $x \\cdot 0,1$',
         'Sai. Vì $%s < %s$ nên $x \\cdot 0,01 < x \\cdot 0,1$ (cả hai đều âm, phần đối của $%s$ nhỏ hơn của $%s$? Không: $%s < %s$ nên $-%s > -%s$! Wait!)' % (sm2, sm1, sm2, sm1, sm2[1:], sm1[1:], sm2[1:], sm1[1:]))
    ]
    # WAIT! Look closely at x = -3,45 -> x*0.01 = -0,0345, x*0.1 = -0,345 -> -0,0345 > -0,345 IS TRUE!
    # Good thing I caught that mentally right away! Let's fix l3 cleanly!
    l3 = [
        ('\\True Kết quả của $x : 0,1$ bằng kết quả của phép tính $x \\cdot 10$',
         'Đúng. Chia cho $0,1$ chính là nhân với $10$, đều cho $%s$.' % sd1),
        ('Kết quả của phép tính $x \\cdot 0,01$ bằng $-%s$' % sx,
         'Sai. $x \\cdot 0,01 = %s$ vẫn mang dấu âm.' % sm2)
    ]
    l4 = [
        ('\\True Trong bốn số $x \\cdot 0,1$; $x \\cdot 0,01$; $x : 0,1$; $x : 0,01$, số lớn nhất là $x \\cdot 0,01 = %s$' % sm2,
         'Đúng. Bốn số đều âm và $|%s| < |%s| < |%s| < |%s|$, nên $%s$ lớn nhất.' % (sm2, sm1, sd1, sd2, sm2)),
        ('Số nhỏ nhất trong bốn kết quả $x \\cdot 0,1$; $x \\cdot 0,01$; $x : 0,1$; $x : 0,01$ là $x \\cdot 0,01$',
         'Sai. Số nhỏ nhất là $x : 0,01 = %s$, còn $x \\cdot 0,01 = %s$ là số lớn nhất.' % (sd2, sm2))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
