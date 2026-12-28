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


def bt_dang17_p3_b3_c6_ds6(self):
    # Dạng 17: Bài toán thực tế lượng nguyên liệu còn lại sau 2 buổi sử dụng (kết quả số thập phân)
    while True:
        M = random.choice([5, 6, 7, 8])
        b1, b2 = random.sample([4, 5, 10, 20], 2)
        u1 = Fraction(random.randint(b1 + 1, 2 * b1 + 2), b1)
        diff = Fraction(random.randint(1, b2 - 1), b2)
        u2 = u1 - diff
        rem = Fraction(M, 1) - (u1 + u2)
        dec_val = Decimal(rem.numerator) / Decimal(rem.denominator)
        s = format(dec_val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        kq_str = s.replace('.', ',')
        if u2 > 0 and u1.denominator > 1 and diff.denominator > 1 and u2.denominator > 1 and rem > Fraction(1, 2) and rem.denominator > 1 and len(kq_str) <= 4 and float(rem) <= 9.99:
            break

    item, unit = random.choice([('bột mì', 'kg'), ('đường trắng', 'kg'), ('dầu ăn', 'lít')])

    noidungcauhoi = ('''Một cửa hàng làm bánh có $%s\\text{ %s}$ %s. Buổi sáng cửa hàng dùng hết $\\dfrac{%s}{%s}\\text{ %s}$, buổi chiều dùng ít hơn buổi sáng $\\dfrac{%s}{%s}\\text{ %s}$. Cuối ngày cửa hàng còn lại bao nhiêu %s %s (viết dưới dạng số thập phân dùng dấu phẩy)?''' % (M, unit, item, u1.numerator, u1.denominator, unit, diff.numerator, diff.denominator, unit, unit, item))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Lượng %s dùng trong buổi chiều là:\\\\
$\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ (%s)}$.\\\\
Lượng %s còn lại cuối ngày là:\\\\
$%s - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) = %s - \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\text{ (%s)}$.\\\\
Vậy đáp án là $%s$.''' % (
        item, u1.numerator, u1.denominator, diff.numerator, diff.denominator, u2.numerator, u2.denominator, unit,
        item, M, u1.numerator, u1.denominator, u2.numerator, u2.denominator, M, (u1 + u2).numerator, (u1 + u2).denominator,
        rem.numerator, rem.denominator, kq_str, unit, kq_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
