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

def bt_dang12_p1_b1_c6_ds6(self):
    # Dạng 12: Kiểm tra và chọn cặp phân số bằng nhau (quy tắc tích chéo)
    a = random.choice([-5, -4, -3, -2, 2, 3, 4, 5])
    b = random.choice([3, 4, 5, 7, 8, 9])
    while math.gcd(abs(a), abs(b)) != 1:
        b = random.choice([3, 5, 7, 11])
    m = random.choice([-4, -3, -2, 2, 3, 4])
    c, d = a * m, b * m

    da = '$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (a, b, c, d)

    # 3 cap sai (khong co tich cheo bang nhau)
    wrong_pairs = []
    # Cap 1: doi dau 1 tu
    wrong_pairs.append('$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (-a, b, c, d))
    # Cap 2: lech tu 1 don vi
    wrong_pairs.append('$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (a, b, c + 1, d))
    # Cap 3: dao nguoc hoac lech mau
    if b != a + 1:
        wrong_pairs.append('$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (a, b, b * m, a * m if b * m != c else a * m + 1))
    else:
        wrong_pairs.append('$\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (a, b, c, d + 2))

    # Dam bao khac nhau va khong cap nao vo tinh bang nhau
    noidungcauhoi = ('Cặp phân số nào sau đây bằng nhau?')

    list_1 = ['\\True ' + da] + wrong_pairs
    random.shuffle(list_1)

    loigiai = ('Áp dụng quy tắc bằng nhau của hai phân số: $\\dfrac{a}{b} = \\dfrac{c}{d}$ nếu $a \\cdot d = b \\cdot c$.\\\\Với cặp $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$, ta có:\\\\$(%s) \\cdot (%s) = %s$ và $(%s) \\cdot (%s) = %s$.\\\\Vì hai tích chéo bằng nhau nên $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (a, b, c, d, a, d, a * d, b, c, b * c, a, b, c, d))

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
