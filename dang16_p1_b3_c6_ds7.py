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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D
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

def bt_dang16_p1_b3_c6_ds7(self):
    # Dạng 16: Chia một số thành ba phần tỉ lệ thuận với các phân số (Thông hiểu)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        def fmt_num(val):
            f = Fraction(val).limit_denominator(10000)
            if f.denominator == 1:
                return str(f.numerator)
            if f.denominator in [2, 4, 5, 8, 10, 20, 25, 50, 100]:
                s = str(float(f)).rstrip('0').rstrip('.')
                return s.replace('.', ',')
            if f < 0:
                return '-\\dfrac{%s}{%s}' % (abs(f.numerator), f.denominator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        def fmt_coef_x(val, var='x'):
            f = Fraction(val).limit_denominator(10000)
            if f == 1:
                return var
            if f == -1:
                return '-%s' % var
            return '%s%s' % (fmt_num(f), var)

        d1, d2, d3, lcm_val = random.choice([
            (2, 3, 4, 12),
            (2, 3, 6, 6),
            (2, 4, 5, 20),
            (3, 4, 6, 12)
        ])
        p1 = lcm_val // d1
        p2 = lcm_val // d2
        p3 = lcm_val // d3
        
        k = random.choice([4, 5, 6, 8, 10])
        tong = (p1 + p2 + p3) * k
        
        x_val = p1 * k
        y_val = p2 * k
        z_val = p3 * k
        min_val = min(x_val, y_val, z_val)
        max_val = max(x_val, y_val, z_val)
        
        du = ['$%s$' % min_val]
        da = random.choice(du)
        
        s = [
            '$%s$' % y_val,
            '$%s$' % max_val,
            '$%s$' % (min_val - k if min_val > k else min_val + k)
        ]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Chia số $%s$ thành ba phần tỉ lệ thuận với $\\dfrac{1}{%s}$; $\\dfrac{1}{%s}$; $\\dfrac{1}{%s}$. Phần nhỏ nhất có giá trị là'''
                         % (tong, d1, d2, d3))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Gọi ba phần cần tìm lần lượt là $x, y, z$ ($x, y, z > 0$).\\\\
    Theo đề bài, ba phần tỉ lệ thuận với $\\dfrac{1}{%s}$; $\\dfrac{1}{%s}$; $\\dfrac{1}{%s}$ nên ta có:
    $$\\dfrac{x}{\\dfrac{1}{%s}} = \\dfrac{y}{\\dfrac{1}{%s}} = \\dfrac{z}{\\dfrac{1}{%s}} \\quad \\text{hay} \\quad %sx = %sy = %sz.$$
    Chia các vế của dãy đẳng thức trên cho $%s$ (là bội chung nhỏ nhất của $%s$; $%s$; $%s$), ta được:
    $$\\dfrac{%sx}{%s} = \\dfrac{%sy}{%s} = \\dfrac{%sz}{%s} \\quad \\text{hay} \\quad \\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s}.$$
    Áp dụng tính chất của dãy tỉ số bằng nhau với $x + y + z = %s$, ta có:
    $$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s} = \\dfrac{x + y + z}{%s + %s + %s} = \\dfrac{%s}{%s} = %s.$$
    Suy ra $x = %s \\cdot %s = %s$; $y = %s \\cdot %s = %s$; $z = %s \\cdot %s = %s$.\\\\
    Vậy phần nhỏ nhất có giá trị là $%s$.'''
                   % (d1, d2, d3, d1, d2, d3, d1, d2, d3,
                      lcm_val, d1, d2, d3,
                      d1, lcm_val, d2, lcm_val, d3, lcm_val,
                      p1, p2, p3, tong,
                      p1, p2, p3, p1, p2, p3, tong, p1 + p2 + p3, k,
                      k, p1, x_val, k, p2, y_val, k, p3, z_val, min_val))
        
    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
