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

def bt_dang17_p2_b2_c6_ds6(self):
    # Dạng 17: Bài toán thực tế chia đều táo hoặc bánh cho nhiều người dưới dạng hỗn số dương
    n_people = random.choice([4, 5, 6, 7])
    q = random.choice([2, 3, 4])
    r = random.choice([1, 2, 3])
    while r >= n_people or math.gcd(r, n_people) != 1:
        r = 1
    n_apples = q * n_people + r

    noidungcauhoi = ('Mẹ có $%s$ quả táo giống nhau và muốn chia đều tất cả số quả táo đó cho $%s$ anh em. Xét tính đúng, sai của các khẳng định sau:' % (n_apples, n_people))

    l1 = [
        ('\\True Phân số biểu thị số quả táo mỗi người con nhận được là $\\dfrac{%s}{%s}$ quả táo' % (n_apples, n_people),
         'Đúng. Chia đều $%s$ quả táo cho $%s$ người thì mỗi người được $%s : %s = \\dfrac{%s}{%s}$ quả táo.' % (n_apples, n_people, n_apples, n_people, n_apples, n_people)),
        ('Phân số biểu thị số quả táo mỗi người con nhận được là $\\dfrac{%s}{%s}$ quả táo' % (n_people, n_apples),
         'Sai. Lấy tổng số táo chia cho số người được $\\dfrac{%s}{%s}$ quả táo.' % (n_apples, n_people))
    ]
    l2 = [
        ('\\True Viết dưới dạng hỗn số dương, mỗi người con được $%s\\dfrac{%s}{%s}$ quả táo' % (q, r, n_people),
         'Đúng. Thực hiện phép chia $%s$ cho $%s$ được thương là $%s$ và dư $%s$, nên $\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$ quả táo.' % (n_apples, n_people, q, r, n_apples, n_people, q, r, n_people)),
        ('Mỗi người nhận được ít hơn $%s$ quả táo nguyên' % (q),
         'Sai. Mỗi người nhận được $%s$ quả táo nguyên và thêm $\\dfrac{%s}{%s}$ quả táo nữa (nhiều hơn $%s$ quả).' % (q, r, n_people, q))
    ]
    l3 = [
        ('\\True Nếu chia trước cho mỗi người $%s$ quả táo nguyên thì còn dư đúng $%s$ quả táo để cắt nhỏ chia đều thành mỗi phần $\\dfrac{%s}{%s}$ quả' % (q, r, r, n_people),
         'Đúng. Đã chia hết $%s \\cdot %s = %s$ quả táo nguyên, còn lại $%s - %s = %s$ quả táo; chia đều $%s$ quả này cho $%s$ người thì mỗi người được thêm $\\dfrac{%s}{%s}$ quả.' % (q, n_people, q * n_people, n_apples, q * n_people, r, r, n_people, r, n_people)),
        ('Sau khi chia mỗi người $%s$ quả táo nguyên thì không còn quả nào dư ra' % (q),
         'Sai. Vì $%s = %s \\cdot %s + %s$ nên vẫn còn dư $%s$ quả táo chưa chia.' % (n_apples, q, n_people, r, r))
    ]
    add_needed = n_people - r
    l4 = [
        ('\\True Cần thêm ít nhất $%s$ quả táo nữa để mỗi người con đều được tròn $%s$ quả táo nguyên' % (add_needed, q + 1),
         'Đúng. Để mỗi người được $%s$ quả cần tổng $%s \\cdot %s = %s$ quả táo, nên cần thêm $%s - %s = %s$ quả nữa.' % (q + 1, q + 1, n_people, (q + 1) * n_people, (q + 1) * n_people, n_apples, add_needed)),
        ('Cần thêm ít nhất $%s$ quả táo nữa để chia vừa hết cho $%s$ anh em' % (add_needed + n_people, n_people),
         'Sai. Chỉ cần thêm $%s$ quả táo nữa là tổng số táo bằng $%s$ (chia hết cho $%s$).' % (add_needed, n_apples + add_needed, n_people))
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
