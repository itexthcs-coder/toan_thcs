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

def bt_dang6_p4_b1_c1_ds7(self):
    # Dạng 6: Tìm số hữu tỉ có mẫu cho trước nằm trong khoảng trên trục số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cau_hinh = random.choice([
            (12, -2, 3, -1, 4),
            (15, -4, 5, -2, 5),
            (20, -3, 4, -2, 5),
            (12, 1, 6, 3, 4)
        ])
        mc, a, b, c, d = cau_hinh
        tu1 = a * (mc // b)
        tu2 = c * (mc // d)
        
        def fmt_fr_raw(t, m):
            if t < 0:
                return "-\\dfrac{%s}{%s}" % (abs(t), m)
            return "\\dfrac{%s}{%s}" % (t, m)
            
        s1 = fmt_fr_raw(a, b)
        s2 = fmt_fr_raw(c, d)
        s1_qd = fmt_fr_raw(tu1, mc)
        s2_qd = fmt_fr_raw(tu2, mc)
        
        cac_tu = list(range(tu1 + 1, tu2))
        chon_3 = cac_tu[:3]
        ans_str = "; ".join([fmt_fr_raw(t, mc) for t in chon_3])
        all_str = "; ".join([fmt_fr_raw(t, mc) for t in cac_tu])
        
        noidungcauhoi = ("""Hãy viết ba số hữu tỉ khác nhau có mẫu số là $%s$, sao cho các điểm biểu diễn của chúng trên trục số đều nằm sau điểm $%s$ và nằm trước điểm $%s$."""
                         % (mc, s1, s2))
        
        loigiai = ("""Trên trục số nằm ngang, điểm biểu diễn số hữu tỉ $x$ nằm sau điểm $%s$ và nằm trước điểm $%s$ khi và chỉ khi $%s < x < %s$.\\\\
Quy đồng mẫu số hai phân số về mẫu số dương $%s$, ta có:\\\\
$%s = %s$ và $%s = %s$.\\\\
Suy ra ta cần tìm ba phân số có dạng $\\dfrac{k}{%s}$ ($k \\in \\mathbb{Z}$) thỏa mãn:\\\\
$%s < \\dfrac{k}{%s} < %s$, hay $%s < k < %s$.\\\\
Vì $k \\in \\mathbb{Z}$ nên $k \\in \\{%s\\}$.\\\\
Do đó tất cả các số hữu tỉ có mẫu số $%s$ thỏa mãn đề bài là: $%s$.\\\\
Vậy ba số hữu tỉ cần tìm có thể chọn là: $%s$."""
                   % (s1, s2, s1, s2,
                      mc, s1, s1_qd, s2, s2_qd,
                      mc, s1_qd, mc, s2_qd, tu1, tu2,
                      "; ".join([str(k) for k in cac_tu]),
                      mc, all_str, ans_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
