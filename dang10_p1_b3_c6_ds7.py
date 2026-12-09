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

def bt_dang10_p1_b3_c6_ds7(self):
    # Dạng 10: Nhận diện bảng giá trị của hai đại lượng tỉ lệ thuận (Nhận biết)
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

        a = random.choice([-4, -3, -2, 2, 3, 4])
        xs_d = [-2, 1, 4]
        ys_d = [a * val for val in xs_d]
        tab_dung = '''\\begin{tabular}{|c|c|c|c|} \\hline $x$ & $%s$ & $%s$ & $%s$ \\\\ \\hline $y$ & $%s$ & $%s$ & $%s$ \\\\ \\hline \\end{tabular}''' % (xs_d[0], xs_d[1], xs_d[2], ys_d[0], ys_d[1], ys_d[2])
        
        xs_s1 = [1, 2, 3]
        k1 = random.choice([3, 4, 5])
        ys_s1 = [k1 * 1, k1 * 2, k1 * 3 + 2]
        tab_sai1 = '''\\begin{tabular}{|c|c|c|c|} \\hline $x$ & $%s$ & $%s$ & $%s$ \\\\ \\hline $y$ & $%s$ & $%s$ & $%s$ \\\\ \\hline \\end{tabular}''' % (xs_s1[0], xs_s1[1], xs_s1[2], ys_s1[0], ys_s1[1], ys_s1[2])
        
        xs_s2 = [2, 3, 6]
        ys_s2 = [6, 4, 2]
        tab_sai2 = '''\\begin{tabular}{|c|c|c|c|} \\hline $x$ & $%s$ & $%s$ & $%s$ \\\\ \\hline $y$ & $%s$ & $%s$ & $%s$ \\\\ \\hline \\end{tabular}''' % (xs_s2[0], xs_s2[1], xs_s2[2], ys_s2[0], ys_s2[1], ys_s2[2])
        
        c3 = random.choice([1, 2, 3])
        xs_s3 = [1, 2, 3]
        ys_s3 = [1 + c3, 2 + c3, 3 + c3]
        tab_sai3 = '''\\begin{tabular}{|c|c|c|c|} \\hline $x$ & $%s$ & $%s$ & $%s$ \\\\ \\hline $y$ & $%s$ & $%s$ & $%s$ \\\\ \\hline \\end{tabular}''' % (xs_s3[0], xs_s3[1], xs_s3[2], ys_s3[0], ys_s3[1], ys_s3[2])
        
        du = [tab_dung]
        da = random.choice(du)
        
        s = [tab_sai1, tab_sai2, tab_sai3]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Bảng số liệu nào dưới đây cho biết hai đại lượng $x$ và $y$ tỉ lệ thuận với nhau?''')
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Hai đại lượng $x$ và $y$ tỉ lệ thuận với nhau khi tỉ số hai giá trị tương ứng của chúng luôn không đổi ($\\dfrac{y_1}{x_1} = \\dfrac{y_2}{x_2} = \\dfrac{y_3}{x_3} = a$).\\\\
    Xét bảng:
    \\begin{center}
    %s
    \\end{center}
    Ta có:
    $$\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s.$$
    Vậy bảng này cho biết hai đại lượng $x$ và $y$ tỉ lệ thuận với nhau theo hệ số tỉ lệ $a = %s$.'''
                   % (tab_dung, ys_d[0], xs_d[0], ys_d[1], xs_d[1], ys_d[2], xs_d[2], a, a))
        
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
