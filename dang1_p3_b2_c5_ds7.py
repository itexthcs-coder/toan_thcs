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

def bt_dang1_p3_b2_c5_ds7(self):
    # Dạng 1: Tìm hiệu phần trăm hai thành phần có tỉ số cho trước trên biểu đồ hình quạt tròn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([2, 3, 4])
        p_d = random.choice([5, 6, 8, 10, 12])
        p_c = k * p_d
        rem = 100 - (p_c + p_d)
        p_a = random.randint(15, rem - 15)
        p_b = rem - p_a
        kq = p_c - p_d
        kq_str = str(kq)

        ang1 = round(p_a * 3.6, 2)
        ang2 = round((p_a + p_b) * 3.6, 2)
        ang3 = round((p_a + p_b + p_c) * 3.6, 2)

        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) circle (1.8cm);\n'
            '\\draw[line width=1pt] (0,0) -- (0:1.8cm);\n'
            '\\draw[line width=1pt] (0,0) -- (%s:1.8cm);\n'
            '\\draw[line width=1pt] (0,0) -- (%s:1.8cm);\n'
            '\\draw[line width=1pt] (0,0) -- (%s:1.8cm);\n'
            '\\node at (%s:1.15cm) {$A: %s\\%%$};\n'
            '\\node at (%s:1.15cm) {$B: %s\\%%$};\n'
            '\\node at (%s:1.15cm) {$C$};\n'
            '\\node at (%s:1.15cm) {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
        ) % (
            ang1, ang2, ang3,
            round(ang1 / 2, 2), p_a,
            round((ang1 + ang2) / 2, 2), p_b,
            round((ang2 + ang3) / 2, 2),
            round((ang3 + 360) / 2, 2)
        )

        noidungcauhoi = (
            'Một biểu đồ hình quạt tròn biểu diễn cơ cấu $4$ phần dữ liệu $A, B, C, D$ như hình vẽ. '
            'Biết $A$ chiếm $%s\\%%$, $B$ chiếm $%s\\%%$, tỉ lệ của $C$ gấp $%s$ lần tỉ lệ của $D$. '
            'Tính hiệu phần trăm giữa phần $C$ và phần $D$ (viết kết quả dưới dạng số nguyên, không kèm kí hiệu phần trăm).\\\n'
            '%s'
            % (p_a, p_b, k, tikz)
        )

        loigiai = (
            'Cả hình tròn biểu diễn toàn bộ dữ liệu ứng với $100\\%%$.\\\n'
            'Tổng tỉ lệ phần trăm của hai phần $C$ và $D$ là: $100\\%% - (%s\\%% + %s\\%%) = %s\\%%$.\\\n'
            'Vì tỉ lệ của $C$ gấp $%s$ lần tỉ lệ của $D$ nên tổng tỉ lệ của $C$ và $D$ bằng $%s + 1 = %s$ lần tỉ lệ của $D$.\\\n'
            'Tỉ lệ phần trăm của phần $D$ là: $\\dfrac{%s\\%%}{%s} = %s\\%%$.\\\n'
            'Tỉ lệ phần trăm của phần $C$ là: $%s \\cdot %s\\%% = %s\\%%$.\\\n'
            'Hiệu phần trăm giữa phần $C$ và phần $D$ là: $%s - %s = %s$.'
            % (p_a, p_b, p_c + p_d, k, k, k + 1, p_c + p_d, k + 1, p_d, k, p_d, p_c, p_c, p_d, kq)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
