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

def bt_dang15_p2_b3_c4_hh6(self):
    a = 2 * randint(3, 6)
    b = a + 2 * randint(2, 4)
    h = 2 * randint(3, 5)
    s0 = ((a + b) * h) // 2
    k = 2 * randint(1, 3)
    tang_k = (k * h) // 2
    s_morong = b * h - s0

    noidungcauhoi = (
        'Cho một hình thang có độ dài đáy nhỏ là $a = %s\\text{ cm}$, đáy lớn là $b = %s\\text{ cm}$ và chiều cao là $h = %s\\text{ cm}$. '
        'Xét tính đúng sai của các khẳng định sau:' % (a, b, h)
    )

    p1 = [
        ('\\True Diện tích của hình thang ban đầu bằng $%s\\text{ cm}^2$' % s0,
         'Đúng. Diện tích ban đầu là $S_0 = \\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a, b, h, s0)),
        ('Diện tích của hình thang ban đầu bằng $%s\\text{ cm}^2$' % (s0 + h),
         'Sai. Diện tích ban đầu là $S_0 = \\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a, b, h, s0)),
    ]
    p2 = [
        ('\\True Nếu tăng đáy nhỏ thêm $%s\\text{ cm}$ và giữ nguyên đáy lớn, chiều cao thì diện tích tăng thêm $%s\\text{ cm}^2$' % (k, tang_k),
         'Đúng. Diện tích mới là $\\dfrac{1}{2} \\cdot (%s + %s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)}$, tăng thêm $%s\\text{ cm}^2$.' % (a, k, b, h, s0 + tang_k, tang_k)),
        ('Nếu tăng đáy nhỏ thêm $%s\\text{ cm}$ và giữ nguyên đáy lớn, chiều cao thì diện tích tăng thêm $%s\\text{ cm}^2$' % (k, k * h),
         'Sai. Diện tích tăng thêm bằng $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (k, h, tang_k)),
    ]
    p3 = [
        ('\\True Nếu tăng chiều cao lên gấp đôi và giữ nguyên hai đáy thì diện tích hình thang tăng lên gấp đôi (bằng $%s\\text{ cm}^2$)' % (2 * s0),
         'Đúng. Khi chiều cao là $2h$, diện tích bằng $\\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s = 2 \\cdot %s\\text{ (cm}^2\\text{)}$.' % (a, b, 2 * h, 2 * s0, s0)),
        ('Nếu tăng chiều cao lên gấp đôi và giữ nguyên hai đáy thì diện tích hình thang tăng lên gấp bốn lần',
         'Sai. Diện tích hình thang tỉ lệ thuận với chiều cao nên khi chiều cao gấp $2$ lần thì diện tích cũng gấp $2$ lần.'),
    ]
    p4 = [
        ('\\True Nếu kéo dài đáy nhỏ thành độ dài bằng đáy lớn $%s\\text{ cm}$ để được hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ thì diện tích tăng thêm $%s\\text{ cm}^2$' % (b, b, h, s_morong),
         'Đúng. Diện tích hình chữ nhật là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$, phần tăng thêm là $%s - %s = %s\\text{ (cm}^2\\text{)}$.' % (b, h, b * h, b * h, s0, s_morong)),
        ('Nếu kéo dài đáy nhỏ thành độ dài bằng đáy lớn $%s\\text{ cm}$ để được hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ thì diện tích tăng thêm $%s\\text{ cm}^2$' % (b, b, h, 2 * s_morong),
         'Sai. Phần diện tích tăng thêm bằng $%s \\cdot %s - %s = %s\\text{ (cm}^2\\text{)}$.' % (b, h, s0, s_morong)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
