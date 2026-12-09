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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang17_p4_b2_c6_ds7(self):
    # Dạng 17: Bài toán thực tế - Phân chia lợi nhuận kinh doanh
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a, b, c = 3, 4, 5
        he_so_tan = random.choice([3, 4, 6])
        def fmt_dec(val):
            return str(val / 10).replace('.', ',')
        t1 = fmt_dec(a * he_so_tan)
        t2 = fmt_dec(b * he_so_tan)
        t3 = fmt_dec(c * he_so_tan)
        k = random.choice([5, 6, 7, 8, 9])
        l1, l2, l3 = a * k, b * k, c * k
        tong_lai = l1 + l2 + l3

        bang = ("""\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
\\textbf{Cửa hàng} & Cửa hàng 1 & Cửa hàng 2 & Cửa hàng 3 \\\\
\\hline
\\textbf{Số hàng nhập (tấn)} & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}""" % (t1, t2, t3))

        noidungcauhoi = ("""Ba cửa hàng cùng nhập một lô hàng nông sản với số lượng được thống kê ở bảng dưới đây:\\\\
%s
Sau khi bán hết lô hàng, tổng tiền lãi thu được là $%s$ triệu đồng được chia theo tỉ lệ số lượng hàng đã nhập. Tính số tiền lãi mỗi cửa hàng nhận được."""
                         % (bang, tong_lai))

        loigiai = ("""Gọi số tiền lãi của ba cửa hàng nhận được lần lượt là $x, y, z$ (triệu đồng, $x, y, z > 0$).\\\\
Theo đề bài, tổng tiền lãi là $%s$ triệu đồng nên $x + y + z = %s$.\\\\
Tỉ lệ số lượng hàng nhập của ba cửa hàng là: $%s : %s : %s = %s : %s : %s = %s : %s : %s$.\\\\
Do đó ta có: $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:
$$\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s} = \\frac{x + y + z}{%s + %s + %s} = \\frac{%s}{%s} = %s.$$
Suy ra $x = %s \\cdot %s = %s$; $y = %s \\cdot %s = %s$; $z = %s \\cdot %s = %s$.\\\\
Vậy số tiền lãi cửa hàng 1, cửa hàng 2, cửa hàng 3 nhận được lần lượt là $%s$ triệu đồng, $%s$ triệu đồng và $%s$ triệu đồng."""
                   % (tong_lai, tong_lai,
                      t1, t2, t3, a * he_so_tan, b * he_so_tan, c * he_so_tan, a, b, c,
                      a, b, c,
                      a, b, c, a, b, c, tong_lai, a + b + c, k,
                      k, a, l1, k, b, l2, k, c, l3,
                      l1, l2, l3))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
