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

def fmt_num(val):
    if isinstance(val, int):
        return str(val)
    if float(val).is_integer():
        return str(int(round(float(val))))
    s = ('%g' % round(float(val), 6)).replace('.', ',')
    return s

def bt_dang15_p3_b3_c6_ds7(self):
    # Dạng 15: Tìm giá trị đại lượng từ bảng giá trị và tổ hợp tuyến tính
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            x1 = random.choice([2, 3, 4, 5])
            x2 = random.choice([-7, -6, -5, -4, -3])
            p = random.choice([2, 3])
            q = random.choice([2, 3, 4])
            denom = p * x1 + q * x2
            if denom == 0:
                continue
            a_val = random.choice([Fraction(-5, 2), Fraction(-3, 2), Fraction(3, 2), Fraction(5, 2), Fraction(-2, 1), Fraction(2, 1), Fraction(-3, 1), Fraction(3, 1)])
            rhs = a_val * denom
            y1_val = a_val * x1
            if rhs.denominator == 1 and y1_val.denominator in [1, 2, 5, 10]:
                rhs_int = int(rhs)
                ans_str = fmt_num(float(y1_val))
                if len(ans_str) <= 4 and abs(rhs_int) <= 100:
                    break

        noidungcauhoi = ('''Cho $x$ và $y$ là hai đại lượng tỉ lệ thuận có bảng giá trị như sau:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
$x$ & $x_1 = %s$ & $x_2 = %s$ \\\\
\\hline
$y$ & $y_1$ & $y_2$ \\\\
\\hline
\\end{tabular}
\\end{center}
Biết rằng $%sy_1 + %sy_2 = %s$. Tính giá trị của $y_1$.'''
                         % (x1, x2, p, q, rhs_int))

        loigiai = ('''Vì $x$ và $y$ là hai đại lượng tỉ lệ thuận nên ta có:\\\\
$\\dfrac{y_1}{x_1} = \\dfrac{y_2}{x_2} \\Rightarrow \\dfrac{y_1}{%s} = \\dfrac{y_2}{%s}$.\\\\
Suy ra $\\dfrac{%sy_1}{%s} = \\dfrac{%sy_2}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$\\dfrac{y_1}{%s} = \\dfrac{%sy_1 + %sy_2}{%s + (%s)} = \\dfrac{%s}{%s} = %s$.\\\\
Suy ra $y_1 = %s \\cdot (%s) = %s$.'''
                   % (x1, x2,
                      p, p*x1, q, q*x2,
                      x1, p, q, p*x1, q*x2, rhs_int, denom, fmt_num(float(a_val)),
                      x1, fmt_num(float(a_val)), ans_str))

        dapan = '\n\\shortans[0]{$%s$}\n' % ans_str

    # Xuất câu trắc nghiệm trả lời ngắn
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
