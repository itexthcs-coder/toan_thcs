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

def bt_dang12_p4_b1_c1_ds7(self):
    # Dạng 12: Chứng minh bất đẳng thức số hữu tỉ tổng quát
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([1, 2, 3])
        if k == 1:
            tu_giua = "a + c"
            mau_giua = "b + d"
            buoc_1 = "ad + ab < bc + ab \\Rightarrow a(b + d) < b(a + c) \\Rightarrow \\dfrac{a}{b} < \\dfrac{a + c}{b + d}"
            buoc_2 = "ad + cd < bc + cd \\Rightarrow d(a + c) < c(b + d) \\Rightarrow \\dfrac{a + c}{b + d} < \\dfrac{c}{d}"
        else:
            tu_giua = "%sa + c" % k
            mau_giua = "%sb + d" % k
            buoc_1 = "ad + %sab < bc + %sab \\Rightarrow a(%sb + d) < b(%sa + c) \\Rightarrow \\dfrac{a}{b} < \\dfrac{%sa + c}{%sb + d}" % (k, k, k, k, k, k)
            buoc_2 = "%sad + cd < %sbc + cd \\Rightarrow d(%sa + c) < c(%sb + d) \\Rightarrow \\dfrac{%sa + c}{%sb + d} < \\dfrac{c}{d}" % (k, k, k, k, k, k)
            
        noidungcauhoi = ("""Cho hai số hữu tỉ dương $\\dfrac{a}{b}$ và $\\dfrac{c}{d}$ (với $a, b, c, d \\in \\mathbb{N}^*$) thỏa mãn $\\dfrac{a}{b} < \\dfrac{c}{d}$. Chứng minh rằng số hữu tỉ $\\dfrac{%s}{%s}$ luôn nằm giữa hai số hữu tỉ đã cho trên trục số (tức là $\\dfrac{a}{b} < \\dfrac{%s}{%s} < \\dfrac{c}{d}$)."""
                         % (tu_giua, mau_giua, tu_giua, mau_giua))
        
        loigiai = ("""Vì $a, b, c, d \\in \\mathbb{N}^*$ và $\\dfrac{a}{b} < \\dfrac{c}{d}$ nên quy đồng mẫu số dương $bd > 0$, ta suy ra:\\\\
$ad < bc$ (1).\\\\
- Cộng cả hai vế của (1) với $%sab$ ($%sab > 0$), ta được:\\\\
$%s$.\\\\
- Cộng cả hai vế của (1) với $cd$ ($cd > 0$), ta được:\\\\
$%s$.\\\\
Từ hai kết quả trên suy ra $\\dfrac{a}{b} < \\dfrac{%s}{%s} < \\dfrac{c}{d}$, nghĩa là trên trục số, điểm biểu diễn số hữu tỉ $\\dfrac{%s}{%s}$ luôn nằm giữa hai điểm biểu diễn $\\dfrac{a}{b}$ và $\\dfrac{c}{d}$."""
                   % ("" if k == 1 else k, "" if k == 1 else k,
                      buoc_1, buoc_2,
                      tu_giua, mau_giua, tu_giua, mau_giua))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
