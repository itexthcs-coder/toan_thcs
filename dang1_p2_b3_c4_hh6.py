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


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_tf_question(noidungcauhoi, pairs):
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        chosen = [random.choice(p) for p in pairs]
        answers = [c[0] for c in chosen]
        if 1 <= count_true_answers(answers) <= 3:
            break

    random.shuffle(chosen)
    shuffled_answers = [c[0] for c in chosen]
    shuffled_solutions = [c[1] for c in chosen]

    content = ('\\begin{minipage}{\\textwidth} \n'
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
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

def bt_dang1_p2_b3_c4_hh6(self):
    k = random.choice([2, 3, 4])
    m = randint(2, 5)
    n = randint(m + 1, m + 4)
    d = k * n
    r = k * m
    a = randint(min(r, 4), d)
    if (d - r) % 2 == 0 and random.random() < 0.5:
        a = (d + r) // 2
    cv_hv = 4 * a
    s_hv = a * a
    cv_hcn = 2 * (d + r)
    s_hcn = d * r
    so_hv_nho = (d // k) * (r // k)

    noidungcauhoi = (
        'Cho hình vuông có độ dài cạnh bằng $%s\\text{ cm}$ và hình chữ nhật có chiều dài $%s\\text{ cm}$, chiều rộng $%s\\text{ cm}$. '
        'Xét tính đúng sai của các khẳng định sau:' % (a, d, r)
    )

    p1 = [
        ('\\True Chu vi của hình vuông là $%s\\text{ cm}$' % cv_hv,
         'Đúng. Chu vi hình vuông là $4 \\cdot %s = %s\\text{ (cm)}$.' % (a, cv_hv)),
        ('Chu vi của hình vuông là $%s\\text{ cm}$' % s_hv,
         'Sai. Chu vi hình vuông là $4 \\cdot %s = %s\\text{ (cm)}$ (không phải $%s\\text{ cm}$).' % (a, cv_hv, s_hv)),
    ]
    p2 = [
        ('\\True Tổng chu vi của hai hình bằng $%s\\text{ cm}$' % (cv_hv + cv_hcn),
         'Đúng. Chu vi hình chữ nhật là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$. Tổng chu vi hai hình là $%s + %s = %s\\text{ (cm)}$.' % (d, r, cv_hcn, cv_hv, cv_hcn, cv_hv + cv_hcn)),
        ('Tổng chu vi của hai hình bằng $%s\\text{ cm}$' % (cv_hv + d + r),
         'Sai. Chu vi hình chữ nhật là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$, nên tổng chu vi là $%s + %s = %s\\text{ (cm)}$.' % (d, r, cv_hcn, cv_hv, cv_hcn, cv_hv + cv_hcn)),
    ]
    diff_s = abs(s_hv - s_hcn)
    if s_hv > s_hcn:
        p3 = [
            ('\\True Diện tích hình vuông lớn hơn diện tích hình chữ nhật là $%s\\text{ cm}^2$' % diff_s,
             'Đúng. Diện tích hình vuông là $%s^2 = %s\\text{ (cm}^2\\text{)}$, diện tích hình chữ nhật là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$, hiệu bằng $%s - %s = %s\\text{ (cm}^2\\text{)}$.' % (a, s_hv, d, r, s_hcn, s_hv, s_hcn, diff_s)),
            ('Diện tích hình chữ nhật lớn hơn diện tích hình vuông là $%s\\text{ cm}^2$' % (diff_s + 4),
             'Sai. Diện tích hình vuông là $%s\\text{ cm}^2$, diện tích hình chữ nhật là $%s\\text{ cm}^2$, nên diện tích hình vuông lớn hơn.' % (s_hv, s_hcn)),
        ]
    elif s_hcn > s_hv:
        p3 = [
            ('\\True Diện tích hình chữ nhật lớn hơn diện tích hình vuông là $%s\\text{ cm}^2$' % diff_s,
             'Đúng. Diện tích hình chữ nhật là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$, diện tích hình vuông là $%s^2 = %s\\text{ (cm}^2\\text{)}$, hiệu bằng $%s - %s = %s\\text{ (cm}^2\\text{)}$.' % (d, r, s_hcn, a, s_hv, s_hcn, s_hv, diff_s)),
            ('Diện tích hình vuông lớn hơn diện tích hình chữ nhật là $%s\\text{ cm}^2$' % (diff_s + 2),
             'Sai. Diện tích hình chữ nhật là $%s\\text{ cm}^2$, lớn hơn diện tích hình vuông là $%s\\text{ cm}^2$.' % (s_hcn, s_hv)),
        ]
    else:
        p3 = [
            ('\\True Hai hình có diện tích bằng nhau và cùng bằng $%s\\text{ cm}^2$' % s_hv,
             'Đúng. Diện tích hình vuông là $%s^2 = %s\\text{ (cm}^2\\text{)}$ và diện tích hình chữ nhật là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a, s_hv, d, r, s_hcn)),
            ('Diện tích hình chữ nhật lớn hơn diện tích hình vuông là $%s\\text{ cm}^2$' % k,
             'Sai. Hai hình có cùng diện tích bằng $%s\\text{ cm}^2$.' % s_hv),
        ]
    p4 = [
        ('\\True Có thể cắt hình chữ nhật trên thành vừa khít $%s$ hình vuông nhỏ có cạnh bằng $%s\\text{ cm}$' % (so_hv_nho, k),
         'Đúng. Vì $%s = %s \\cdot %s$ và $%s = %s \\cdot %s$ nên số hình vuông nhỏ cạnh $%s\\text{ cm}$ ghép thành hình chữ nhật là $%s \\cdot %s = %s$ (hình).' % (d, n, k, r, m, k, k, n, m, so_hv_nho)),
        ('Chỉ có thể cắt hình chữ nhật trên thành tối đa $%s$ hình vuông nhỏ có cạnh bằng $%s\\text{ cm}$' % (so_hv_nho - 1, k),
         'Sai. Chia chiều dài thành $%s$ phần và chiều rộng thành $%s$ phần bằng $%s\\text{ cm}$ thì được $%s \\cdot %s = %s$ hình vuông nhỏ.' % (n, m, k, n, m, so_hv_nho)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
