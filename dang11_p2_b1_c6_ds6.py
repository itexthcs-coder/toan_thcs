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

def bt_dang11_p2_b1_c6_ds6(self):
    # Dạng 11: Đổi các số đo thời gian và độ dài về phân số tối giản và so sánh
    t1 = random.choice([12, 15, 20, 24, 30, 40, 45])
    t2 = random.choice([75, 80, 90, 105])
    f1 = Fraction(t1, 60)
    f2 = Fraction(t2, 60)

    cm_v = random.choice([25, 35, 45, 75, 80])
    f_cm = Fraction(cm_v, 100)
    dm_v = random.choice([4, 6, 8])
    f_dm = Fraction(dm_v, 10)

    noidungcauhoi = ('Xét tính đúng, sai của các khẳng định sau về việc viết số đo đại lượng dưới dạng phân số tối giản:')

    l1 = [
        ('\\True $%s$ phút viết theo đơn vị giờ dưới dạng phân số tối giản bằng $\\dfrac{%s}{%s}$ giờ' % (t1, f1.numerator, f1.denominator),
         'Đúng. Ta có $%s$ phút $= \\dfrac{%s}{60}$ giờ; chia cả tử và mẫu cho ước chung lớn nhất là $%s$ được $\\dfrac{%s}{%s}$ giờ.' % (t1, t1, math.gcd(t1, 60), f1.numerator, f1.denominator)),
        ('$%s$ phút viết theo đơn vị giờ dưới dạng phân số tối giản bằng $\\dfrac{%s}{%s}$ giờ' % (t1, f1.denominator, f1.numerator),
         'Sai. $1$ giờ có $60$ phút nên phải lấy $%s : 60 = \\dfrac{%s}{%s}$ giờ (không phải $\\dfrac{%s}{%s}$).' % (t1, f1.numerator, f1.denominator, f1.denominator, f1.numerator))
    ]
    l2 = [
        ('\\True $%s$ phút lớn hơn $1$ giờ và bằng $\\dfrac{%s}{%s}$ giờ' % (t2, f2.numerator, f2.denominator),
         'Đúng. Ta có $%s$ phút $= \\dfrac{%s}{60} = \\dfrac{%s}{%s}$ giờ (tối giản).' % (t2, t2, f2.numerator, f2.denominator)),
        ('$%s$ phút bằng $\\dfrac{%s}{100}$ giờ' % (t2, t2),
         'Sai. $1$ giờ chỉ có $60$ phút (không phải $100$ phút), nên $%s$ phút $= \\dfrac{%s}{60} = \\dfrac{%s}{%s}$ giờ.' % (t2, t2, f2.numerator, f2.denominator))
    ]
    l3 = [
        ('\\True $%s\\text{ cm}$ viết theo đơn vị mét dưới dạng phân số tối giản bằng $\\dfrac{%s}{%s}\\text{ m}$' % (cm_v, f_cm.numerator, f_cm.denominator),
         'Đúng. Vì $1\\text{ m} = 100\\text{ cm}$ nên $%s\\text{ cm} = \\dfrac{%s}{100} = \\dfrac{%s}{%s}\\text{ m}$.' % (cm_v, cm_v, f_cm.numerator, f_cm.denominator)),
        ('$%s\\text{ cm}$ bằng $\\dfrac{%s}{%s}\\text{ m}$' % (cm_v, f_cm.numerator, f_cm.denominator * 2),
         'Sai. Rút gọn $\\dfrac{%s}{100}$ cho ước chung lớn nhất $%s$ ta được $\\dfrac{%s}{%s}\\text{ m}$.' % (cm_v, math.gcd(cm_v, 100), f_cm.numerator, f_cm.denominator))
    ]
    same_len = (f_cm == f_dm)
    if same_len:
        l4 = [
            ('\\True Độ dài $%s\\text{ cm}$ và $%s\\text{ dm}$ khi đổi sang mét biểu thị hai phân số bằng nhau ($\\dfrac{%s}{%s}\\text{ m}$)' % (cm_v, dm_v, f_cm.numerator, f_cm.denominator),
             'Đúng. Vì $%s\\text{ cm} = \\dfrac{%s}{%s}\\text{ m}$ và $%s\\text{ dm} = \\dfrac{%s}{10} = \\dfrac{%s}{%s}\\text{ m}$.' % (cm_v, f_cm.numerator, f_cm.denominator, dm_v, dm_v, f_dm.numerator, f_dm.denominator)),
            ('Độ dài $%s\\text{ cm}$ và $%s\\text{ dm}$ biểu thị hai phân số khác nhau theo đơn vị mét' % (cm_v, dm_v),
             'Sai. Cả hai độ dài đều đổi ra bằng $\\dfrac{%s}{%s}\\text{ m}$.' % (f_cm.numerator, f_cm.denominator))
        ]
    else:
        l4 = [
            ('\\True Đổi $%s\\text{ dm}$ sang mét ta được phân số tối giản là $\\dfrac{%s}{%s}\\text{ m}$, khác với $\\dfrac{%s}{%s}\\text{ m}$ của $%s\\text{ cm}$' % (dm_v, f_dm.numerator, f_dm.denominator, f_cm.numerator, f_cm.denominator, cm_v),
             'Đúng. Vì $%s\\text{ dm} = \\dfrac{%s}{10} = \\dfrac{%s}{%s}\\text{ m}$ và kiểm tra tích chéo thấy khác $\\dfrac{%s}{%s}\\text{ m}$.' % (dm_v, dm_v, f_dm.numerator, f_dm.denominator, f_cm.numerator, f_cm.denominator)),
            ('Hai độ dài $%s\\text{ cm}$ và $%s\\text{ dm}$ khi đổi sang mét đều cho phân số tối giản bằng nhau' % (cm_v, dm_v),
             'Sai. $%s\\text{ cm} = \\dfrac{%s}{%s}\\text{ m}$ còn $%s\\text{ dm} = \\dfrac{%s}{%s}\\text{ m}$, hai phân số này không bằng nhau.' % (cm_v, f_cm.numerator, f_cm.denominator, dm_v, f_dm.numerator, f_dm.denominator))
        ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
