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

def bt_dang16_p1_b2_c5_hh6(self):
    # Dạng 16: Đếm số ô vuông nhỏ ít nhất cần vẽ thêm để được hình nhận O làm tâm đối xứng (TikZ)
    # Luoi 6x6 step 0.5cm -> O tai (1.5, 1.5)
    mau = random.choice(['m3', 'm4_co1', 'm5', 'm4_khong'])
    if mau == 'm3':
        # 3 o ben trai-tren, khong cap nao doi xung qua O -> can them 3 o
        cells = [(0.5, 1.5), (0.5, 2.0), (1.0, 2.0)]
        ans = 3
        wrongs = [1, 2, 4]
        giai = 'Cả $3$ ô tô xám ban đầu đều chưa có ô đối xứng tương ứng qua $O$, nên cần tô thêm ít nhất $3$ ô nữa để được hình nhận $O$ làm tâm đối xứng.'
    elif mau == 'm4_co1':
        # 4 o: trong do co 1 cap da doi xung qua O ((1.0, 1.5) va (1.5, 1.0)) + 2 o chua co doi xung -> can them 2 o!
        cells = [(1.0, 1.5), (1.5, 1.0), (0.5, 2.0), (1.0, 2.0)]
        ans = 2
        wrongs = [1, 3, 4]
        giai = 'Trong $4$ ô đã tô xám, có hai ô sát điểm $O$ đã đối xứng với nhau qua $O$; hai ô còn lại ở góc trên bên trái chưa có ô đối xứng tương ứng qua $O$. Do đó chỉ cần tô thêm ít nhất $2$ ô vuông nhỏ nữa.'
    elif mau == 'm5':
        # 5 o: trong do co 1 cap da doi xung qua O ((1.0, 2.0) va (1.5, 0.5)) + 3 o chua co doi xung -> can them 3 o!
        cells = [(1.0, 2.0), (1.5, 0.5), (0.5, 1.5), (0.5, 2.0), (1.0, 1.5)]
        ans = 3
        wrongs = [2, 4, 5]
        giai = 'Trong $5$ ô đã tô, ô nằm phía trên-bên trái sát đường dọc và ô phía dưới-bên phải sát đường dọc đã đối xứng nhau qua $O$. Còn lại $3$ ô chưa có ảnh đối xứng qua $O$, nên cần tô thêm ít nhất $3$ ô.'
    else:
        # 4 o ben tren/trai, khong cap nao doi xung qua O -> can them 4 o!
        cells = [(0.5, 2.0), (1.0, 2.0), (1.0, 2.5), (1.5, 2.0)]
        ans = 4
        wrongs = [2, 3, 5]
        giai = 'Cả $4$ ô tô xám ban đầu đều nằm phía trên hoặc bên trái $O$ và không có hai ô nào đối xứng nhau qua $O$. Do đó cần tô thêm ít nhất $4$ ô vuông nhỏ nữa.'

    fills = ''.join([
        '\\fill[black!22] (%s,%s) rectangle (%s,%s);\n\\draw[line width=0.9pt] (%s,%s) rectangle (%s,%s);\n'
        % (x, y, x + 0.5, y + 0.5, x, y, x + 0.5, y + 0.5)
        for x, y in cells
    ])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.5cm, black!25, very thin] (0,0) grid (3.0,3.0);\n'
        '%s'
        '\\fill (1.5,1.5) circle (1.8pt) node[below right] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (fills)
    )

    noidungcauhoi = (
        'Trên lưới ô vuông dưới đây, cần tô thêm ít nhất bao nhiêu ô vuông nhỏ nữa để thu được một hình nhận điểm $O$ làm tâm đối xứng?\n%s'
        % (tikz)
    )
    da = '$%s$ ô' % (ans)
    das1, das2, das3 = '$%s$ ô' % (wrongs[0]), '$%s$ ô' % (wrongs[1]), '$%s$ ô' % (wrongs[2])

    list_1 = ['\\True ' + str(da), str(das1), str(das2), str(das3)]
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(giai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
