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


def bt_dang10_p3_b3_c6_ds6(self):
    # Dạng 10: Tìm số nguyên x lớn nhất (hoặc nhỏ nhất) thỏa mãn x/m + a/b < c/d - e/f (hoặc >)
    while True:
        m = random.choice([4, 5, 6, 8])
        b, d, f = random.sample([3, 4, 5, 6], 3)
        a = random.choice([i for i in range(-b + 1, b) if i != 0 and math.gcd(abs(i), b) == 1])
        c = random.choice([i for i in range(1, 2 * d) if math.gcd(i, d) == 1])
        e = random.choice([i for i in range(1, f) if math.gcd(i, f) == 1])
        bound = Fraction(c, d) - Fraction(e, f) - Fraction(a, b)
        mode = random.choice(['max', 'min'])
        # x/m < bound <=> x < bound * m
        prod = bound * m
        if mode == 'max':
            x_ans = (prod.numerator // prod.denominator - 1) if prod.denominator == 1 else (prod.numerator // prod.denominator)
            sym = '<'
            ask_w = 'lớn nhất'
        else:
            x_ans = prod.numerator // prod.denominator + 1
            sym = '>'
            ask_w = 'nhỏ nhất'
        if bound.denominator > 1 and -50 <= x_ans <= 50:
            break

    kq_str = str(x_ans)
    mc = math.lcm(m, bound.denominator)

    noidungcauhoi = ('''Tìm số nguyên $x$ %s thỏa mãn bất đẳng thức $\\dfrac{x}{%s} + \\dfrac{%s}{%s} %s \\dfrac{%s}{%s} - \\dfrac{%s}{%s}$.''' % (ask_w, m, a, b, sym, c, d, e, f))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Chuyển phân số $\\dfrac{%s}{%s}$ sang vế phải và tính hiệu:\\\\
$\\dfrac{x}{%s} %s \\dfrac{%s}{%s} - \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Quy đồng về mẫu số chung $%s$: $\\dfrac{%sx}{%s} %s \\dfrac{%s}{%s} \\Rightarrow %sx %s %s$.\\\\
Thử chọn các số nguyên $x$, giá trị nguyên %s thỏa mãn là $x = %s$.\\\\
Vậy đáp án là $%s$.''' % (
        a, b,
        m, sym, c, d, e, f, a, b, bound.numerator, bound.denominator,
        mc, mc // m, mc, sym, bound.numerator * (mc // bound.denominator), mc,
        mc // m, sym, bound.numerator * (mc // bound.denominator),
        ask_w, kq_str, kq_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
