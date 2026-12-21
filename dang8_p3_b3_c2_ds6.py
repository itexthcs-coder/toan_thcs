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

def bt_dang8_p3_b3_c2_ds6(self):
    # Find prime number x such that n is divisible by (x + k) - choose n, k so ONLY ONE prime x satisfies!
    # Example: 24 : (x + 1) -> divs of 24 are 1,2,3,4,6,8,12,24 -> x in {0,1,2,3,5,7,11,23} (too many primes).
    # Pick n = 2*p or n = 3*p with k such that only 1 prime x works!
    # E.g. 15 : (x + 1) -> divs 1,3,5,15 -> x in {0, 2, 4, 14} -> ONLY prime is x = 2!!
    # Check 21 : (x + 2) -> divs 1,3,7,21 -> x in {1, 5, 19} (2 primes).
    # Check 14 : (x + 1) -> divs 1,2,7,14 -> x in {0, 1, 6, 13} -> ONLY prime is x = 13!
    # Check 10 : (x + 3) -> divs 1,2,5,10 -> x in {2, 7} -> 2 primes.
    # Let's build a verified pool of (n, k, unique_prime_x)!
    pool = [
        (15, 1, 2),   # divs 1,3,5,15 -> x: 0,2,4,14 -> prime: 2
        (14, 1, 13),  # divs 1,2,7,14 -> x: 0,1,6,13 -> prime: 13
        (22, 1, 1),   # wait 1 not prime! 22-1=21 not prime -> no prime! Skip!
        (26, 1, 1),   # x: 0,1,12,25 -> none! Skip!
        (35, 2, 5),   # divs 1,5,7,35 -> x: 3, 5, 33 -> 3 and 5! Skip!
        (15, 3, 2),   # divs 1,3,5,15 -> x: 0, 2, 12 -> ONLY prime: 2!
        (21, 4, 17),  # divs 1,3,7,21 -> x: 3, 17 -> two! Skip!
        (26, 3, 23),  # divs 1,2,13,26 -> x: 10, 23 -> ONLY prime: 23!
        (34, 3, 31),  # divs 1,2,17,34 -> x: 14, 31 -> ONLY prime: 31!
        (38, 1, 37),  # divs 1,2,19,38 -> x: 0, 1, 18, 37 -> ONLY prime: 37!
    ]
    n, k, ans = random.choice([(15, 1, 2), (14, 1, 13), (15, 3, 2), (26, 3, 23), (34, 3, 31), (38, 1, 37)])
    divs = [d for d in range(1, n + 1) if n % d == 0]
    cand_x = [d - k for d in divs if d >= k]
    noidungcauhoi = "Tìm số nguyên tố $x$ thỏa mãn $%s \\vdots (x + %s)$." % (n, k)
    dapan = "\\shortans[0]{$%s$}\n" % str(ans)
    loigiai = (
        "Vì $%s \\vdots (x + %s)$ nên $(x + %s) \\in \\text{Ư}(%s) = \\{%s\\}$.\\\\"
        "Với $x \\in \\mathbb{N}$, ta tìm được $x \\in \\{%s\\}$.\\\\"
        "Vì $x$ là số nguyên tố nên giá trị duy nhất thỏa mãn là $x = %s$."
        % (n, k, k, n, "; ".join(str(d) for d in divs), "; ".join(str(v) for v in cand_x), ans)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
