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

def bt_dang13_p2_b1_c6_ds6(self):
    # Dạng 13: Rút gọn phân số chứa tích và tổng hợp ở tử số, mẫu số (Vận dụng tính chất phân phối để rút gọn)
    a = random.choice([5, 7, 11, 13])
    b = random.choice([4, 6, 8, 9])
    c = random.choice([2, 3, 5])
    while math.gcd(a, b + c) != 1 or b + c > 12:
        b = random.choice([2, 3, 4, 6, 8])
        c = random.choice([1, 2, 3])
    m = random.choice([3, 4, 5, 6])
    tu_val = a * (b + c)
    mau_val = (b + c) * m
    fr = Fraction(tu_val, mau_val)

    noidungcauhoi = ('Cho phân số $K = \\dfrac{%s \\cdot %s + %s \\cdot %s}{%s \\cdot %s}$ (khi tính giá trị tử số và mẫu số). Xét tính đúng, sai của các khẳng định sau:' % (a, b, a, c, b + c, m))

    l1 = [
        ('\\True Tử số của phân số $K$ tính được bằng $%s \\cdot (%s + %s) = %s$' % (a, b, c, tu_val),
         'Đúng. Áp dụng tính chất phân phối của phép nhân đối với phép cộng: $%s \\cdot %s + %s \\cdot %s = %s \\cdot (%s + %s) = %s \\cdot %s = %s$.' % (a, b, a, c, a, b, c, a, b + c, tu_val)),
        ('Tử số của phân số $K$ bằng $%s$' % (a + b + c),
         'Sai. Phải tính tích rồi cộng (hoặc đặt thừa số chung $%s$), nên tử số bằng $%s \\cdot (%s + %s) = %s$.' % (a, a, b, c, tu_val))
    ]
    l2 = [
        ('\\True Tử số và mẫu số của $K$ có ước chung là $%s$' % (b + c),
         'Đúng. Vì tử số là $%s \\cdot %s$ và mẫu số là $%s \\cdot %s$, cả hai cùng chia hết cho $%s$.' % (a, b + c, b + c, m, b + c)),
        ('Không thể rút gọn cho $%s$ vì trên tử có phép cộng' % (b + c),
         'Sai. Sau khi đặt thừa số chung ở tử số được $%s \\cdot %s$, tử và mẫu đều có thừa số chung $%s$ nên rút gọn được cho $%s$.' % (a, b + c, b + c, b + c))
    ]
    l3 = [
        ('\\True Rút gọn $K$ bằng cách chia cả tử và mẫu cho $%s$ ta được $\\dfrac{%s}{%s}$' % (b + c, a, m),
         'Đúng. Ta có $K = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$.' % (a, b + c, b + c, m, a, m)),
        ('Nếu chia trực tiếp cho số hạng $%s$ ở trên tử và dưới mẫu ta được $K = \\dfrac{%s \\cdot %s + %s}{%s}$' % (b, a, b, a, m),
         'Sai. Chỉ được chia cả tử và mẫu cho \\textbf{ước chung của toàn bộ tử số và mẫu số}, không được tự ý gạch từng số hạng trong tổng.')
    ]
    l4 = [
        ('\\True Phân số tối giản bằng $K$ là $\\dfrac{%s}{%s}$' % (fr.numerator, fr.denominator),
         'Đúng. Rút gọn phân số $\\dfrac{%s}{%s}$ về tối giản (ước chung lớn nhất của $%s$ và $%s$ là $%s$) ta được $\\dfrac{%s}{%s}$.' % (a, m, a, m, math.gcd(a, m), fr.numerator, fr.denominator)),
        ('Phân số $K$ sau khi rút gọn có giá trị nhỏ hơn $1$' if fr > 1 else 'Phân số $K$ sau khi rút gọn có giá trị lớn hơn $1$',
         'Sai. Vì $K = \\dfrac{%s}{%s}$ %s $1$.' % (fr.numerator, fr.denominator, 'lớn hơn' if fr > 1 else 'nhỏ hơn hoặc bằng'))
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
