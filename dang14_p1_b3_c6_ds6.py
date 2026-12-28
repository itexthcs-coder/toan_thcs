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

def bt_dang14_p1_b3_c6_ds6(self):
    # Dạng 14: Cộng phân số có mẫu âm (đưa về mẫu dương rồi quy đồng cộng)
    while True:
        b1, b2 = random.sample([3, 4, 5, 6, 8, 9], 2)
        mc = math.lcm(b1, b2)
        if mc > 36:
            continue
        a1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(-b2 + 1, b2) if i != 0 and math.gcd(abs(i), b2) == 1])
        # Phan so 1 co mau am: a1 / (-b1) = -a1 / b1
        fr = Fraction(-a1, b1) + Fraction(a2, b2)
        if fr != 0 and fr.denominator > 1:
            break

    k1, k2 = mc // b1, mc // b2
    n1, n2 = -a1 * k1, a2 * k2
    s_tu = n1 + n2
    da = '$\\dfrac{%s}{%s}$' % (fr.numerator, fr.denominator)
    fr_pos = Fraction(a1, b1) + Fraction(a2, b2)
    w_pos = ('$%s$' % fr_pos.numerator) if fr_pos.denominator == 1 else '$\\dfrac{%s}{%s}$' % (fr_pos.numerator, fr_pos.denominator)
    cand_wrongs = [
        '$\\dfrac{%s}{%s}$' % (-fr.numerator, fr.denominator),
        w_pos,
        '$\\dfrac{%s}{%s}$' % (a1 + a2, -b1 + b2 if -b1 + b2 != 0 else b1 + b2),
        '$\\dfrac{%s}{%s}$' % (fr.numerator + 1, fr.denominator)
    ]
    wrongs = []
    for w in cand_wrongs:
        if w != da and w not in wrongs:
            wrongs.append(w)
        if len(wrongs) == 3:
            break
    off = 2
    while len(wrongs) < 3:
        w = '$\\dfrac{%s}{%s}$' % (fr.numerator + off, fr.denominator)
        if w != da and w not in wrongs:
            wrongs.append(w)
        off += 1

    list_1 = ['\\True ' + da] + wrongs
    random.shuffle(list_1)

    noidungcauhoi = ('Tính tổng $\\dfrac{%s}{-%s} + \\dfrac{%s}{%s}$ (kết quả viết ở dạng phân số tối giản có mẫu dương)' % (a1, b1, a2, b2))
    loigiai = ('Đưa phân số có mẫu âm về mẫu dương: $\\dfrac{%s}{-%s} = \\dfrac{-%s}{%s}$.\\\\Quy đồng về mẫu chung $\\text{BCNN}(%s, %s) = %s$ rồi cộng:\\\\$\\dfrac{-%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (a1, b1, a1, b1, b1, b2, mc, a1, b1, a2, b2, n1, mc, n2, mc, s_tu, mc, fr.numerator, fr.denominator))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[0]) + '}\n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
