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

def bt_dang3_p4_b2_c2_ds6(self):
    a1 = random.randint(140, 260) * 10 + random.choice([2, 4, 6, 8])
    b1 = random.randint(110, 190) * 10 + 5
    a2 = random.randint(180, 280) * 10
    b2 = random.randint(90, 140) * 10 + random.choice([2, 4, 6, 8])
    a3 = random.randint(140, 240) * 10 + 5
    b3 = random.randint(110, 190) * 10
    a4 = random.randint(160, 250) * 10 + random.choice([2, 4, 6, 8])
    b4 = random.randint(90, 140) * 10

    noidungcauhoi = (
        "Không thực hiện phép tính, hãy cho biết các tổng (hiệu) sau có chia hết cho $2$ không? Có chia hết cho $5$ không? Giải thích.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $A = %s + %s$ và $B = %s - %s$ (xét tính chia hết cho $2$).\n"
        "\\item $C = %s + %s$ và $D = %s - %s$ (xét tính chia hết cho $5$).\n"
        "\\end{enumEX}"
        % (fmt_int_space(a1), fmt_int_space(b1), fmt_int_space(a2), fmt_int_space(b2), fmt_int_space(a3), fmt_int_space(b3), fmt_int_space(a4), fmt_int_space(b4))
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Xét tính chia hết cho $2$:\\\\\n"
        "- Vì $%s$ tận cùng là $%s$ ($\\vdots 2$) còn $%s$ tận cùng là $5$ ($\\not\\vdots 2$) nên $A \\not\\vdots 2$.\\\\\n"
        "- Vì $%s$ tận cùng là $0$ ($\\vdots 2$) và $%s$ tận cùng là $%s$ ($\\vdots 2$) nên $B \\vdots 2$.\n"
        "\\item Xét tính chia hết cho $5$:\\\\\n"
        "- Vì $%s$ tận cùng là $5$ ($\\vdots 5$) và $%s$ tận cùng là $0$ ($\\vdots 5$) nên $C \\vdots 5$.\\\\\n"
        "- Vì $%s$ tận cùng là $%s$ ($\\not\\vdots 5$) còn $%s$ tận cùng là $0$ ($\\vdots 5$) nên $D \\not\\vdots 5$.\n"
        "\\end{enumEX}"
        % (
            fmt_int_space(a1), a1 % 10, fmt_int_space(b1),
            fmt_int_space(a2), fmt_int_space(b2), b2 % 10,
            fmt_int_space(a3), fmt_int_space(b3),
            fmt_int_space(a4), a4 % 10, fmt_int_space(b4)
        )
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
