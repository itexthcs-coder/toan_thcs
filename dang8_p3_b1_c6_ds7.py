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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang8_p3_b1_c6_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            a = random.choice([2, 4, 5])
            b = random.choice([i for i in range(-9, 10) if i != 0])
            c = random.choice([3, 4, 5, 6, 8])
            e = random.choice([2, 4, 5])
            m = random.choice([2, 3, 4, 5, 6, 7])
            if (m * e * 10) % c != 0 or (m * e) % c == 0:
                continue
            d_int = (m * e * 10) // c
            x1 = Fraction(m - b, a)
            x2 = Fraction(-m - b, a)
            if x1 > 0 and x2 < 0:
                ask_pos = random.choice([True, False])
                val = x1 if ask_pos else x2
                cond_text = 'giá trị dương của $x$' if ask_pos else 'giá trị âm của $x$'
                if (val * 100).denominator == 1:
                    if val.denominator == 1:
                        kq_str = str(val.numerator)
                    else:
                        dec_val = Decimal(val.numerator) / Decimal(val.denominator)
                        kq_str = str(dec_val.normalize()).replace('.', ',')
                    if len(kq_str) <= 4:
                        break

        d_str = str(Decimal(d_int) / Decimal(10)).replace('.', ',')
        abs_expr = '|%sx %s %s|' % (a, '+' if b > 0 else '-', abs(b))
        in_expr = '%sx %s %s' % (a, '+' if b > 0 else '-', abs(b))
        cd_dec = Decimal(c * d_int) / Decimal(10)
        cd_str = str(cd_dec.normalize()).replace('.', ',')
        x1_str = str(x1.numerator) if x1.denominator == 1 else str((Decimal(x1.numerator)/Decimal(x1.denominator)).normalize()).replace('.', ',')
        x2_str = str(x2.numerator) if x2.denominator == 1 else str((Decimal(x2.numerator)/Decimal(x2.denominator)).normalize()).replace('.', ',')

        noidungcauhoi = ('''Cho tỉ lệ thức $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$. Tìm %s.'''
                         % (abs_expr, c, d_str, e, cond_text))

        loigiai = ('''Ta có:\\*
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$\\*
Suy ra $%s \\cdot %s = %s \\cdot %s$\\*
$%s \\cdot %s = %s$\\*
$%s = %s$\\*
Suy ra $%s = %s$ hoặc $%s = -%s$.\\*
Trường hợp 1: $%s = %s \\Rightarrow %sx = %s \\Rightarrow x = %s$.\\*
Trường hợp 2: $%s = -%s \\Rightarrow %sx = %s \\Rightarrow x = %s$.\\*
Đối chiếu điều kiện đề bài, ta nhận $x = %s$.\\*
Vậy giá trị cần tìm là $x = %s$.'''
                   % (abs_expr, c, d_str, e,
                      e, abs_expr, c, d_str,
                      e, abs_expr, cd_str,
                      abs_expr, m,
                      in_expr, m, in_expr, m,
                      in_expr, m, a, m - b, x1_str,
                      in_expr, m, a, -m - b, x2_str,
                      kq_str, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % str(kq_str)
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
