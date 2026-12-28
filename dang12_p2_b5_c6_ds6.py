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


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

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

def bt_dang12_p2_b5_c6_ds6(self):
    # Dạng 12: Bài toán hai bước lấy phân số của số x và phần còn lại sau lần 1
    while True:
        f1 = Fraction(random.choice([1, 2]), random.choice([3, 4, 5]))
        f_rem1 = Fraction(1) - f1
        f2_of_rem = Fraction(random.choice([1, 2, 3]), random.choice([3, 4, 5]))
        f2 = f_rem1 * f2_of_rem
        f_final = f_rem1 - f2
        if f1.denominator > 1 and f2_of_rem.denominator > 1 and f_final > 0:
            x_true = f_final.denominator * random.choice([2, 3, 4])
            R = int(x_true * f_final)
            if 10 <= x_true <= 120:
                break

    noidungcauhoi = ('Cho một số dương $x$. Lần thứ nhất lấy đi $%s$ của $x$; lần thứ hai lấy đi $%s$ phần còn lại sau lần thứ nhất thì còn lại đúng $%s$. Xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_frac(f1), _fmt_frac(f2_of_rem), R
    ))

    l1 = [
        ('\\True Sau lần thứ nhất, phần còn lại chiếm $%s$ của số $x$' % _fmt_frac(f_rem1),
         'Đúng. Phần còn lại sau lần thứ nhất là $1 - %s = %s$ của số $x$.' % (_fmt_frac(f1), _fmt_frac(f_rem1))),
        ('Lần thứ hai lấy đi $%s$ của số $x$ ban đầu' % _fmt_frac(f2_of_rem),
         'Sai. Lần thứ hai lấy $%s$ phần còn lại, tức là $%s \\cdot %s = %s$ của $x$.' % (_fmt_frac(f2_of_rem), _fmt_frac(f_rem1), _fmt_frac(f2_of_rem), _fmt_frac(f2)))
    ]
    l2 = [
        ('\\True Giá trị $%s$ còn lại sau cùng tương ứng với $%s$ của số $x$' % (R, _fmt_frac(f_final)),
         'Đúng. Phần còn lại sau lần 2 là $%s - %s = %s$ của $x$.' % (_fmt_frac(f_rem1), _fmt_frac(f2), _fmt_frac(f_final))),
        ('Giá trị $%s$ còn lại sau cùng tương ứng với $%s$ của số $x$' % (R, _fmt_frac(f1 + f2_of_rem if (Fraction(1) - f1 - f2_of_rem <= 0 or Fraction(1) - f1 - f2_of_rem == f_final) else Fraction(1) - f1 - f2_of_rem)),
         'Sai. Tỉ lệ phần còn lại sau cùng là $%s$.' % _fmt_frac(f_final))
    ]
    l3 = [
        ('\\True Giá trị của số $x$ ban đầu bằng $%s$' % x_true,
         'Đúng. $x = %s : %s = %s$.' % (R, _fmt_frac(f_final), x_true)),
        ('Giá trị của số $x$ ban đầu bằng $%s$' % (R * 2),
         'Sai. Tìm đúng được $x = %s : %s = %s$.' % (R, _fmt_frac(f_final), x_true))
    ]
    take1 = int(x_true * f1)
    l4 = [
        ('\\True Lần thứ nhất đã lấy đi giá trị bằng $%s$' % take1,
         'Đúng. $%s \\cdot %s = %s$.' % (x_true, _fmt_frac(f1), take1)),
        ('Giá trị lấy đi ở lần thứ hai bằng giá trị lấy đi ở lần thứ nhất' if take1 != int(x_true * f2) else 'Giá trị lấy đi ở lần thứ hai lớn hơn $x$',
         'Sai. Lần 1 lấy $%s$, lần 2 lấy $%s$.' % (take1, int(x_true * f2)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
