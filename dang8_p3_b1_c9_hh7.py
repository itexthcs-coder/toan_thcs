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



def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 4))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    return str(val)

def bt_dang8_p3_b1_c9_hh7(self):
    # Dạng 8: Tìm giá trị nguyên nhỏ nhất/lớn nhất của cạnh x = BC để góc A nhỏ nhất hoặc lớn nhất (kết hợp BĐT tam giác)
    b = random.choice([4, 5, 6])
    c = b + random.choice([3, 4, 5])  # c > b
    # Đặt AB = c, AC = b, BC = x (x nguyên)
    if random.choice([True, False]):
        # Để góc A nhỏ nhất => BC = x phải nhỏ nhất (nhỏ hơn b và nhỏ hơn c) => x < b; kết hợp BĐT tam giác x > c - b => x_min = c - b + 1
        # Cần c - b + 1 < b <=> c < 2b - 1 (luôn đúng vì c - b <= 5 và b >= 4 => nếu b=4, c=9? Kiểm tra c - b + 1 < b!)
        while c - b + 1 >= b:
            b = random.choice([5, 6, 7])
            c = b + random.choice([2, 3])
        ans = c - b + 1
        ask = 'nhỏ nhất'
        goal = 'góc $\\widehat{A}$ nhỏ nhất'
        reason = 'để $\\widehat{A}$ nhỏ nhất thì cạnh $BC = x$ phải nhỏ hơn $AC = %s$ ($x < %s$), đồng thời theo bất đẳng thức tam giác $x > %s - %s = %s$. Vì $x \\in \\mathbb{Z}$ nên giá trị nhỏ nhất là $x = %s$' % (b, b, c, b, c - b, ans)
    else:
        # Để góc A lớn nhất => BC = x phải lớn nhất => x > c; kết hợp BĐT tam giác x < b + c => x_max = b + c - 1
        ans = b + c - 1
        ask = 'lớn nhất'
        goal = 'góc $\\widehat{A}$ lớn nhất'
        reason = 'để $\\widehat{A}$ lớn nhất thì cạnh $BC = x$ phải lớn hơn $AB = %s$ ($x > %s$), đồng thời theo bất đẳng thức tam giác $x < %s + %s = %s$. Vì $x \\in \\mathbb{Z}$ nên giá trị lớn nhất là $x = %s$' % (c, c, b, c, b + c, ans)

    kq_str = str(ans)
    noidungcauhoi = ('Cho $\\Delta ABC$ có $AC = %s\\text{ cm}$; $AB = %s\\text{ cm}$ và $BC = x\\text{ cm}$ (với $x \\in \\mathbb{Z}$). Tìm giá trị %s của $x$ để trong $\\Delta ABC$, %s.' % (b, c, ask, goal))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trong $\\Delta ABC$, %s.' % reason)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
