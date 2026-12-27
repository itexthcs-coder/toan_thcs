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

def bt_dang20_p2_b1_c6_ds6(self):
    # Dạng 20: Bài toán thực tế thống kê thu gom và tái chế rác thải nhựa (phân số tối giản & bằng nhau)
    total_kg = random.choice([120, 150, 180, 200, 240])
    nhua_kg = random.choice([40, 45, 50, 60, 75])
    giay_kg = random.choice([30, 36, 40, 50])
    while nhua_kg + giay_kg >= total_kg:
        nhua_kg = 45
        giay_kg = 30
    khac_kg = total_kg - nhua_kg - giay_kg

    f_nhua = Fraction(nhua_kg, total_kg)
    f_taiche = Fraction(nhua_kg + giay_kg, total_kg)
    f_khac = Fraction(khac_kg, total_kg)

    # Kiem tra nhua_kg / total_kg voi truong B:
    mul_b = random.choice([2, 3])
    nhua_b = nhua_kg * mul_b
    tot_b = total_kg * mul_b

    noidungcauhoi = ('Trong đợt phát động bảo vệ môi trường biển, Trường $A$ thu gom được tất cả $%s\\text{ kg}$ rác thải, gồm $%s\\text{ kg}$ rác thải nhựa, $%s\\text{ kg}$ giấy tái chế và phần còn lại là rác thải khác. Trường $B$ thu gom được tổng cộng $%s\\text{ kg}$ rác thải, trong đó có $%s\\text{ kg}$ rác thải nhựa. Xét tính đúng, sai của các khẳng định sau:' % (total_kg, nhua_kg, giay_kg, tot_b, nhua_b))

    l1 = [
        ('\\True Khối lượng rác thải nhựa ở Trường $A$ chiếm $\\dfrac{%s}{%s}$ tổng lượng rác thu gom' % (f_nhua.numerator, f_nhua.denominator),
         'Đúng. Tỉ số rác thải nhựa của Trường $A$ là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (rút gọn cho $%s$).' % (nhua_kg, total_kg, f_nhua.numerator, f_nhua.denominator, math.gcd(nhua_kg, total_kg))),
        ('Khối lượng rác thải nhựa ở Trường $A$ chiếm $\\dfrac{%s}{%s}$ tổng lượng rác thu gom' % (f_nhua.numerator + 1, f_nhua.denominator),
         'Sai. Rút gọn $\\dfrac{%s}{%s}$ ta được phân số tối giản $\\dfrac{%s}{%s}$.' % (nhua_kg, total_kg, f_nhua.numerator, f_nhua.denominator))
    ]
    l2 = [
        ('\\True Tỉ lệ rác thải nhựa so với tổng lượng rác thu gom của Trường $A$ và Trường $B$ bằng nhau vì $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (nhua_kg, total_kg, nhua_b, tot_b),
         'Đúng. Nhân cả tử và mẫu của $\\dfrac{%s}{%s}$ với $%s$ ta được đúng $\\dfrac{%s}{%s}$ (cùng rút gọn về $\\dfrac{%s}{%s}$).' % (nhua_kg, total_kg, mul_b, nhua_b, tot_b, f_nhua.numerator, f_nhua.denominator)),
        ('Trường $B$ có tỉ lệ rác thải nhựa cao hơn Trường $A$ vì thu được $%s\\text{ kg} > %s\\text{ kg}$' % (nhua_b, nhua_kg),
         'Sai. Tổng lượng rác của Trường $B$ cũng gấp $%s$ lần Trường $A$ nên $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$, tức tỉ lệ rác nhựa của hai trường bằng nhau.' % (mul_b, nhua_kg, total_kg, nhua_b, tot_b))
    ]
    l3 = [
        ('\\True Tổng khối lượng rác nhựa và giấy tái chế của Trường $A$ chiếm $\\dfrac{%s}{%s}$ tổng lượng rác của trường' % (f_taiche.numerator, f_taiche.denominator),
         'Đúng. Tổng khối lượng hai loại là $%s + %s = %s\\text{ (kg)}$, chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ tổng lượng rác.' % (nhua_kg, giay_kg, nhua_kg + giay_kg, nhua_kg + giay_kg, total_kg, f_taiche.numerator, f_taiche.denominator)),
        ('Khối lượng giấy tái chế nhiều hơn khối lượng rác thải nhựa' if giay_kg <= nhua_kg else 'Khối lượng rác thải nhựa lớn hơn tổng khối lượng giấy và rác thải khác',
         'Sai. Trong Trường $A$, rác thải nhựa nặng $%s\\text{ kg}$, giấy nặng $%s\\text{ kg}$ và rác khác nặng $%s\\text{ kg}$.' % (nhua_kg, giay_kg, khac_kg))
    ]
    l4 = [
        ('\\True Lượng rác thải khác ở Trường $A$ là $%s\\text{ kg}$ và chiếm $\\dfrac{%s}{%s}$ tổng lượng rác của trường' % (khac_kg, f_khac.numerator, f_khac.denominator),
         'Đúng. Khối lượng rác khác là $%s - %s - %s = %s\\text{ (kg)}$, chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ tổng lượng rác.' % (total_kg, nhua_kg, giay_kg, khac_kg, khac_kg, total_kg, f_khac.numerator, f_khac.denominator)),
        ('Nếu Trường $B$ muốn giảm phân nửa lượng rác nhựa xuống còn $%s\\text{ kg}$ nhưng vẫn giữ tổng lượng rác $%s\\text{ kg}$ thì tỉ lệ mới vẫn bằng $\\dfrac{%s}{%s}$' % (nhua_b // 2, tot_b, f_nhua.numerator, f_nhua.denominator),
         'Sai. Khi giữ nguyên mẫu $%s$ mà giảm tử xuống một nửa thì phân số mới không còn bằng $\\dfrac{%s}{%s}$ nữa.' % (tot_b, f_nhua.numerator, f_nhua.denominator))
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
