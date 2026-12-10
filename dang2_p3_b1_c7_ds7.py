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

def bt_dang2_p3_b1_c7_ds7(self):
    # Dạng 2: Tính giá trị biểu thức phân thức khi biết tỉ số của hai biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            tu_ti = randint(1, 7)
            mau_ti = random.choice([2, 4, 5, 8])
            if math.gcd(tu_ti, mau_ti) != 1:
                continue
            a1 = randint(2, 7)
            b1 = random.choice([i for i in range(-6, 7) if i != 0])
            a2 = randint(1, 5)
            b2 = randint(1, 6)
            num_val = Rational(a1 * tu_ti + b1 * mau_ti, 1)
            den_val = Rational(a2 * tu_ti + b2 * mau_ti, 1)
            if den_val == 0 or num_val == 0:
                continue
            res = Rational(num_val, den_val)
            if res.q == 1:
                kq_str = str(int(res))
            else:
                number = Decimal(str(float(res)))
                if res * 10 == int(res * 10):
                    kq = number.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
                elif res * 100 == int(res * 100):
                    kq = number.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
                else:
                    continue
                kq_str = str(kq).replace('.', ',')
            if len(kq_str) <= 4 and -999 < float(res) < 9999:
                break

        dau_b1 = '+' if b1 > 0 else '-'
        str_b1 = 'y' if abs(b1) == 1 else '%sy' % abs(b1)
        str_a2 = 'x' if a2 == 1 else '%sx' % a2
        str_b2 = 'y' if b2 == 1 else '%sy' % b2
        tu_str = '%sx %s %s' % (a1, dau_b1, str_b1)
        mau_str = '%s + %s' % (str_a2, str_b2)

        noidungcauhoi = ('''Cho $x, y$ là hai số khác $0$ thỏa mãn $\\dfrac{x}{y} = \\dfrac{%s}{%s}$. Tính giá trị của biểu thức $B = \\dfrac{%s}{%s}$.'''
                         % (tu_ti, mau_ti, tu_str, mau_str))

        loigiai = ('''Từ $\\dfrac{x}{y} = \\dfrac{%s}{%s}$, suy ra $x = \\dfrac{%s}{%s}y$.\\\\
Thay $x = \\dfrac{%s}{%s}y$ vào biểu thức $B$, ta được:\\\\
$B = \\dfrac{%s \\cdot \\dfrac{%s}{%s}y %s %s}{%s + %s} = \\dfrac{\\left(%s %s %s\\right)y}{\\left(%s + %s\\right)y} = %s$.'''
                   % (tu_ti, mau_ti, tu_ti, mau_ti,
                      tu_ti, mau_ti,
                      a1, tu_ti, mau_ti, dau_b1, str_b1, str_a2.replace('x', '\\dfrac{%s}{%s}y' % (tu_ti, mau_ti)), str_b2,
                      latex(Rational(a1 * tu_ti, mau_ti)), dau_b1, abs(b1),
                      latex(Rational(a2 * tu_ti, mau_ti)), b2, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
