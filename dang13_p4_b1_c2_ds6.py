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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang13_p4_b1_c2_ds6(self):
    m = random.choice([5, 6, 7, 8, 9])
    r1 = random.randint(2, m - 1)
    r2 = m - r1
    a = m * random.randint(4, 9) + r1
    b = m * random.randint(3, 8) + r2
    k = random.randint(2, 4)
    val_k = k * a + b
    rem_k = val_k % m

    noidungcauhoi = (
        "Cho hai số tự nhiên $a = %s$ và $b = %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm số dư của $a$ và $b$ khi chia cho $%s$. Từ đó giải thích vì sao tổng $(a + b)$ chia hết cho $%s$.\n"
        "\\item Xét xem biểu thức $%s \\cdot a + b$ có chia hết cho $%s$ hay không? Nếu không, cần thêm ít nhất bao nhiêu đơn vị vào $%s \\cdot a + b$ để được một bội của $%s$?\n"
        "\\end{enumEX}"
        % (a, b, m, m, k, m, k, m)
    )
    if rem_k == 0:
        b_txt = (
            "Ta có $%s \\cdot a + b = %s \\cdot %s + %s = %s + %s = %s = %s \\cdot %s$, chia hết cho $%s$.\\\\\n"
            "Vậy biểu thức đã là bội của $%s$ (không cần cộng thêm hoặc cộng thêm $0$ đơn vị)."
            % (k, k, a, b, k * a, b, val_k, val_k // m, m, m, m)
        )
    else:
        b_txt = (
            "Ta có $%s \\cdot a + b = %s \\cdot %s + %s = %s + %s = %s$.\\\\\n"
            "Vì $%s = %s \\cdot %s + %s$ (chia $%s$ dư $%s$) nên $(%s \\cdot a + b) \\not\\vdots %s$.\\\\\n"
            "Để được một bội của $%s$, cần cộng thêm ít nhất $%s - %s = %s$ đơn vị."
            % (k, k, a, b, k * a, b, val_k, val_k, val_k // m, m, rem_k, m, rem_k, k, m, m, m, rem_k, m - rem_k)
        )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ta có $a = %s = %s \\cdot %s + %s$ (dư $%s$) và $b = %s = %s \\cdot %s + %s$ (dư $%s$).\\\\\n"
        "Tổng hai số dư là $%s + %s = %s \\vdots %s$, hơn nữa $a + b = %s = %s \\cdot %s$, nên $(a + b) \\vdots %s$.\n"
        "\\item %s\n"
        "\\end{enumEX}"
        % (a, a // m, m, r1, r1, b, b // m, m, r2, r2, r1, r2, m, m, a + b, (a + b) // m, m, m, b_txt)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
