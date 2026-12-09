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

def bt_dang6_p3_b1_c6_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            whole = random.choice([1, 2, 3])
            den_m = random.choice([2, 4, 5])
            num_m = random.choice([i for i in range(1, den_m) if math.gcd(i, den_m) == 1])
            mix_frac = Fraction(whole * den_m + num_m, den_m)
            b_int = random.choice([-25, -15, -12, 12, 15, 25])
            c_int = random.choice([-48, -36, -32, -24, 24, 32, 36, 48])
            val = mix_frac * Fraction(c_int, b_int)
            if (val * 100).denominator == 1:
                if val.denominator == 1:
                    kq_str = str(val.numerator)
                else:
                    dec_val = Decimal(val.numerator) / Decimal(val.denominator)
                    kq_str = str(dec_val.normalize()).replace('.', ',')
                if len(kq_str) <= 4 and -999 <= float(val) <= 9999:
                    break

        b_str = str(Decimal(b_int) / Decimal(10)).replace('.', ',')
        c_str = str(Decimal(c_int) / Decimal(10)).replace('.', ',')
        mix_latex = '%s\\dfrac{%s}{%s}' % (whole, num_m, den_m)
        imp_latex = '\\dfrac{%s}{%s}' % (mix_frac.numerator, mix_frac.denominator)
        b_frac = Fraction(b_int, 10)
        c_frac = Fraction(c_int, 10)
        b_frac_l = '\\dfrac{%s}{%s}' % (b_frac.numerator, b_frac.denominator)
        c_frac_l = '\\dfrac{%s}{%s}' % (c_frac.numerator, c_frac.denominator)
        prod_ac = mix_frac * c_frac
        prod_ac_l = str(prod_ac.numerator) if prod_ac.denominator == 1 else '\\dfrac{%s}{%s}' % (prod_ac.numerator, prod_ac.denominator)

        noidungcauhoi = ('''Tìm giá trị của $x$ (với $x \\neq 0$) biết $%s : x = (%s) : (%s)$.'''
                         % (mix_latex, b_str, c_str))

        loigiai = ('''Đổi $%s = %s$; $%s = %s$ và $%s = %s$.\\*
Tỉ lệ thức đã cho trở thành:\\*
$\\dfrac{%s}{x} = \\dfrac{%s}{%s}$\\*
Suy ra $x \\cdot \\left(%s\\right) = %s \\cdot \\left(%s\\right)$\\*
$x \\cdot \\left(%s\\right) = %s$\\*
$x = %s : \\left(%s\\right) = %s$.\\*
Vậy $x = %s$.'''
                   % (mix_latex, imp_latex, b_str, b_frac_l, c_str, c_frac_l,
                      imp_latex, b_frac_l, c_frac_l,
                      b_frac_l, imp_latex, c_frac_l,
                      b_frac_l, prod_ac_l,
                      prod_ac_l, b_frac_l, kq_str, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % str(kq_str)
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
