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

def bt_dang9_p4_b1_c2_ds6(self):
    diff1 = random.choice([6, 8, 10, 12])
    b1 = random.randint(1, 3)
    a1 = b1 + diff1
    divs1 = [d for d in range(1, diff1 + 1) if diff1 % d == 0]
    vx = [d - b1 for d in divs1 if d >= b1]

    m2 = random.choice([2, 3])
    p2 = random.randint(1, 3)
    r2 = random.choice([6, 8, 9, 10, 12])
    n2 = m2 * p2 + r2
    divs2 = [d for d in range(1, r2 + 1) if r2 % d == 0]
    vy = [d - p2 for d in divs2 if d >= p2]

    noidungcauhoi = (
        "Tìm tất cả các số tự nhiên $x, y$ thỏa mãn:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $(x + %s) \\vdots (x + %s)$.\n"
        "\\item $(%sy + %s) \\vdots (y + %s)$.\n"
        "\\end{enumEX}"
        % (a1, b1, m2, n2, p2)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ta viết $x + %s = (x + %s) + %s$.\\\\\n"
        "Vì $(x + %s) \\vdots (x + %s)$, nên để $(x + %s) \\vdots (x + %s)$ thì $%s \\vdots (x + %s)$, tức $(x + %s) \\in \\text{Ư}(%s) = \\{%s\\}$.\\\\\n"
        "Do $x + %s \\ge %s$ nên $x + %s \\in \\{%s\\} \\Rightarrow x \\in \\{%s\\}$.\n"
        "\\item Ta phân tích: $%sy + %s = %s(y + %s) + %s$.\\\\\n"
        "Vì $%s(y + %s) \\vdots (y + %s)$, nên để $(%sy + %s) \\vdots (y + %s)$ thì $%s \\vdots (y + %s)$, suy ra $(y + %s) \\in \\text{Ư}(%s) = \\{%s\\}$.\\\\\n"
        "Do $y + %s \\ge %s$ nên $y + %s \\in \\{%s\\} \\Rightarrow y \\in \\{%s\\}$.\n"
        "\\end{enumEX}"
        % (
            a1, b1, diff1, b1, b1, a1, b1, diff1, b1, b1, diff1, "; ".join(str(d) for d in divs1),
            b1, b1, b1, "; ".join(str(d) for d in divs1 if d >= b1), "; ".join(str(v) for v in vx),
            m2, n2, m2, p2, r2, m2, p2, p2, m2, n2, p2, r2, p2, p2, r2, "; ".join(str(d) for d in divs2),
            p2, p2, p2, "; ".join(str(d) for d in divs2 if d >= p2), "; ".join(str(v) for v in vy)
        )
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
