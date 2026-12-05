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


def fmt_dec(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f') if val != val.to_integral() else str(int(val))
    elif isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
    else:
        s = str(val)
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def fmt_frac(fr):
    fr = Fraction(fr)
    if fr.denominator == 1:
        return str(fr.numerator)
    if fr.numerator < 0:
        return '-\\dfrac{%s}{%s}' % (-fr.numerator, fr.denominator)
    return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

def fmt_frac_signed(fr):
    fr = Fraction(fr)
    if fr < 0:
        return '(%s)' % fmt_frac(fr)
    return fmt_frac(fr)

def bt_dang13_p1_b4_c1_ds7(self):
    # Dạng 13: Tính giá trị biểu thức có chứa nhiều tầng dấu ngoặc
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a = Decimal(random.choice(['1.5', '2.5', '3.5']))
        b = random.choice([2, 4])
        c = Decimal(random.choice(['3', '4', '5']))
        d_sub = Decimal(random.choice(['0.5', '1.5']))
        
        lt = d_sub * d_sub
        ngoac_tron = c - lt
        tich = Decimal(b) * ngoac_tron
        ngoac_vuong = a + tich
        ans = ngoac_vuong / Decimal(2)
        
        da = '$%s$' % fmt_dec(ans)
        s = [
            '$%s$' % fmt_dec(ans + Decimal('1')),
            '$%s$' % fmt_dec(ngoac_vuong),
            '$%s$' % fmt_dec(ans - Decimal('0.5'))
        ]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Tính giá trị của biểu thức $B = \\left[%s + %s \\cdot \\left(%s - %s^2\\right)\\right] : 2$\\\\
\\\\begin{center}
\\\\begin{tabular}{|c|c|c|}
\\\\hline
\\\\textbf{Bước 1: Ngoặc tròn} & \\\\textbf{Bước 2: Ngoặc vuông} & \\\\textbf{Bước 3: Ngoài ngoặc} \\\\
\\\\hline
$\left(%s - %s^2\\\\right)$ & $\\\\left[%s + %s \\\\cdot (\\\\dots)\\\\right]$ & $[\\\\dots] : 2$ \\\\
\\\\hline
\\\\end{tabular}
\\end{center}''' % (fmt_dec(a), b, fmt_dec(c), fmt_dec(d_sub), fmt_dec(c), fmt_dec(d_sub), fmt_dec(a), b))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Thực hiện theo thứ tự ngoặc tròn $()$ trước, sau đó đến ngoặc vuông $[]$, cuối cùng là phép chia ngoài ngoặc:
\\\\begin{align*}
B &= \\\\left[%s + %s \\\\cdot \\\\left(%s - %s\\\\right)\\\\right] : 2 \\\\
&= \\\\left(%s + %s \\\\cdot %s\\\\right) : 2 \\\\
&= \\\\left(%s + %s\\\\right) : 2 \\\\
&= %s : 2 = %s.
\\end{align*}''' % (fmt_dec(a), b, fmt_dec(c), fmt_dec(lt),
                      fmt_dec(a), b, fmt_dec(ngoac_tron),
                      fmt_dec(a), fmt_dec(tich),
                      fmt_dec(ngoac_vuong), fmt_dec(ans)))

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
