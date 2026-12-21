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

def bt_dang1_p4_b3_c2_ds6(self):
    nums = random.sample([2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 6)
    nums.sort()
    p_list = []
    c_list = []
    rows_empty = []
    rows_filled = []
    for n in nums:
        divs = [d for d in range(1, n + 1) if n % d == 0]
        if len(divs) == 2:
            p_list.append(str(n))
        else:
            c_list.append(str(n))
        rows_empty.append("$%s$ & ? & ?" % (n))
        rows_filled.append("$%s$ & $%s$ & $%s$" % (n, "; ".join(str(x) for x in divs), len(divs)))

    while len(p_list) < 2 or len(c_list) < 2:
        nums = [3, 4, 5, 8, 10, 11]
        p_list = ["3", "5", "11"]
        c_list = ["4", "8", "10"]
        rows_empty = ["$%s$ & ? & ?" % (n) for n in nums]
        rows_filled = []
        for n in nums:
            divs = [d for d in range(1, n + 1) if n % d == 0]
            rows_filled.append("$%s$ & $%s$ & $%s$" % (n, "; ".join(str(x) for x in divs), len(divs)))

    t_empty = " \\\\\n\\hline\n".join(rows_empty)
    t_filled = " \\\\\n\\hline\n".join(rows_filled)

    noidungcauhoi = (
        "Cho các số tự nhiên: $%s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm các ước và số lượng ước của mỗi số trên bằng cách hoàn thành bảng sau:\n"
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|}\n"
        "\\hline\n"
        "Số & Các ước & Số ước \\\\\n"
        "\\hline\n"
        "%s \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        "\\item Hãy chia các số trên thành hai nhóm: nhóm các số nguyên tố và nhóm các hợp số.\n"
        "\\end{enumEX}"
        % ("; ".join(str(x) for x in nums), t_empty)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bảng tìm các ước và số ước hoàn chỉnh:\n"
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|}\n"
        "\\hline\n"
        "Số & Các ước & Số ước \\\\\n"
        "\\hline\n"
        "%s \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        "\\item Dựa vào số lượng ước:\\\\\n"
        "- Nhóm số nguyên tố (chỉ có $2$ ước): $%s$.\\\\\n"
        "- Nhóm hợp số (có nhiều hơn $2$ ước): $%s$.\n"
        "\\end{enumEX}"
        % (t_filled, "; ".join(p_list), "; ".join(c_list))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
