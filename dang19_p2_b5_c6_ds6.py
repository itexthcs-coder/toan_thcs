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

def bt_dang19_p2_b5_c6_ds6(self):
    # Dạng 19 (Ứng dụng): Bài toán hộp sữa tươi sử dụng qua hai ngày (mở rộng Bài 6.46)
    while True:
        f1 = Fraction(1, random.choice([4, 5, 6]))
        f2 = Fraction(1, random.choice([3, 4, 5]))
        if f1 != f2:
            f_rem = Fraction(1) - f1 - f2
            lcm_d = math.lcm(f1.denominator, f2.denominator)
            V = lcm_d * random.choice([50, 60, 100])
            if 800 <= V <= 2000 and f_rem > 0:
                break

    v1 = int(V * f1)
    v2 = int(V * f2)
    v_rem = int(V * f_rem)

    noidungcauhoi = ('Mẹ mua cho Lan một hộp sữa tươi loại $%s\\text{ ml}$. Ngày đầu Lan uống $%s$ hộp sữa; ngày thứ hai Lan uống tiếp $%s$ hộp sữa ban đầu. Xét tính đúng, sai của các khẳng định sau:' % (
        V, _fmt_frac(f1), _fmt_frac(f2)
    ))

    l1 = [
        ('\\True Trong ngày đầu tiên, Lan đã uống $%s\\text{ ml}$ sữa' % v1,
         'Đúng. Lượng sữa uống ngày đầu là $%s \\cdot %s = %s\\text{ ml}$.' % (V, _fmt_frac(f1), v1)),
        ('Trong ngày thứ hai, Lan uống được $%s\\text{ ml}$ sữa' % (v2 + 50),
         'Sai. Lượng sữa uống ngày thứ hai là $%s \\cdot %s = %s\\text{ ml}$.' % (V, _fmt_frac(f2), v2))
    ]
    l2 = [
        ('\\True Sau hai ngày, hộp sữa tươi còn lại $%s$ phần hộp' % _fmt_frac(f_rem),
         'Đúng. Phần sữa còn lại chiếm $1 - %s - %s = %s$ (hộp).' % (_fmt_frac(f1), _fmt_frac(f2), _fmt_frac(f_rem))),
        ('Sau hai ngày, hộp sữa tươi còn lại $%s$ phần hộp' % _fmt_frac(f1 + f2),
         'Sai. $%s$ là tổng phần sữa đã uống trong hai ngày; phần còn lại là $%s$.' % (_fmt_frac(f1 + f2), _fmt_frac(f_rem)))
    ]
    l3 = [
        ('\\True Lượng sữa tươi còn lại sau hai ngày là $%s\\text{ ml}$' % v_rem,
         'Đúng. Lượng sữa còn lại là $%s \\cdot %s = %s\\text{ ml}$.' % (V, _fmt_frac(f_rem), v_rem)),
        ('Lượng sữa tươi còn lại ít hơn lượng sữa đã uống ngày đầu',
         'Sai. Còn lại $%s\\text{ ml}$, nhiều hơn ngày đầu ($%s\\text{ ml}$).' % (v_rem, v1))
    ]
    l4 = [
        ('\\True Tổng lượng sữa Lan đã uống trong cả hai ngày là $%s\\text{ ml}$' % (v1 + v2),
         'Đúng. Tổng lượng sữa đã uống là $%s + %s = %s\\text{ ml}$.' % (v1, v2, v1 + v2)),
        ('Ngày đầu Lan uống nhiều hơn ngày thứ hai' if v1 < v2 else 'Ngày thứ hai Lan uống nhiều hơn ngày đầu',
         'Sai. Ngày đầu uống $%s\\text{ ml}$, ngày thứ hai uống $%s\\text{ ml}$.' % (v1, v2))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
