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

def bt_dang12_p2_b1_c5_hh6(self):
    # Dạng 12: Phân tích quy trình gấp giấy 2 lần và cắt góc để tạo lỗ đối xứng ở tâm (TikZ)
    a = random.choice([6, 8, 10])
    b = random.choice([4, 5, 7])
    while b == a:
        b = 5
    x = random.choice([2, 3])
    y = random.choice([1, 2, 3])
    while y == x or x >= a or y >= b:
        x = 2
        y = 3

    dai = 2 * a
    rong = 2 * b
    dt_to = dai * rong
    dt_lo = 2 * x * y
    dt_con = dt_to - dt_lo

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=0.9pt] (0,0)--(3.0,0)--(3.0,2.0)--(0,2.0)--cycle;\n'
        '\\draw[line width=1pt, dashed] (0,-0.3)--(0,2.3) node[above] {Nếp gấp $1$};\n'
        '\\draw[line width=1pt, dashed] (-0.3,0)--(3.3,0) node[right] {Nếp gấp $2$};\n'
        '\\fill[black!15] (0,0)--(1.1,0)--(0,1.2)--cycle;\n'
        '\\draw[line width=1.2pt] (1.1,0)--(0,1.2);\n'
        '\\node[below] at (0.55,0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,0.6) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (x, y)
    )

    noidungcauhoi = (
        'Một tờ giấy hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ được gấp đôi theo chiều dọc rồi gấp đôi tiếp theo chiều ngang để thu được mảnh giấy bốn lớp kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ (với hai nếp gấp vuông góc như hình vẽ). Tại góc chung của hai nếp gấp, người ta cắt bỏ một tam giác vuông có hai cạnh góc vuông là $%s\\text{ cm}$ và $%s\\text{ cm}$ rồi mở phẳng toàn bộ tờ giấy ra. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (dai, rong, a, b, x, y, tikz)
    )

    l1 = [
        ('\\True Lỗ cắt ở chính giữa tờ giấy khi mở ra là một hình thoi',
         'Đúng. Do cắt theo đường xiên qua bốn lớp giấy đối xứng qua hai nếp gấp vuông góc, bốn cạnh cắt có độ dài bằng nhau và hai đường chéo vuông góc ($%s\\text{ cm}$ và $%s\\text{ cm}$ khác nhau) tạo thành một hình thoi.' % (2 * x, 2 * y)),
        ('Lỗ cắt ở chính giữa tờ giấy khi mở ra là một hình chữ nhật không có cạnh bằng nhau',
         'Sai. Bốn đường cắt đối xứng đều có độ dài bằng nhau và hai đường chéo vuông góc theo hai nếp gấp nên lỗ cắt là hình thoi.')
    ]
    l2 = [
        ('\\True Hình thoi vừa cắt ra ở chính giữa tờ giấy có hai đường chéo dài $%s\\text{ cm}$ và $%s\\text{ cm}$' % (2 * x, 2 * y),
         'Đúng. Khi mở ra theo hai nếp gấp, mỗi cạnh góc vuông của tam giác bị cắt được nhân đôi nên hai đường chéo hình thoi có độ dài là $2 \\cdot %s = %s\\text{ cm}$ và $2 \\cdot %s = %s\\text{ cm}$.' % (x, 2 * x, y, 2 * y)),
        ('Hình thoi vừa cắt ra có hai đường chéo bằng $%s\\text{ cm}$ và $%s\\text{ cm}$' % (x, y),
         'Sai. Độ dài $%s\\text{ cm}$ và $%s\\text{ cm}$ mới chỉ là một nửa đường chéo; khi mở tờ giấy ra, hai đường chéo lần lượt là $%s\\text{ cm}$ và $%s\\text{ cm}$.' % (x, y, 2 * x, 2 * y))
    ]
    l3 = [
        ('\\True Tờ giấy sau khi cắt lỗ ở giữa có đúng $2$ trục đối xứng là hai đường nếp gấp',
         'Đúng. Cả hình chữ nhật $%s\\text{ cm} \\times %s\\text{ cm}$ ($%s \\neq %s$) và hình thoi lỗ cắt ($%s \\neq %s$) đều có cùng $2$ trục đối xứng là hai đường nếp gấp.' % (dai, rong, dai, rong, 2 * x, 2 * y)),
        ('Tờ giấy sau khi cắt lỗ ở giữa có $4$ trục đối xứng',
         'Sai. Vì $%s\\text{ cm} \\neq %s\\text{ cm}$ nên tờ giấy hình chữ nhật ban đầu và phần còn lại chỉ có đúng $2$ trục đối xứng.' % (dai, rong))
    ]
    l4 = [
        ('\\True Diện tích phần giấy còn lại sau khi mở ra bằng $%s\\text{ cm}^2$' % (dt_con),
         'Đúng. Diện tích tờ giấy ban đầu là $%s \\cdot %s = %s\\text{ cm}^2$. Diện tích lỗ hình thoi là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$. Phần còn lại có diện tích $%s - %s = %s\\text{ cm}^2$.' % (dai, rong, dt_to, 2 * x, 2 * y, dt_lo, dt_to, dt_lo, dt_con)),
        ('Diện tích phần lỗ cắt ra khi mở tờ giấy bằng $%s\\text{ cm}^2$' % (x * y),
         'Sai. Có $4$ lớp giấy nên tổng diện tích phần bị cắt bỏ là $4 \\cdot \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.' % (x, y, dt_lo))
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= sum('\\True' in x for x in answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    sa, ss = zip(*combined)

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
