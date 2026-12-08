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

def bt_dang4_p3_b2_c5_ds7(self):
    # Dạng 4: Tìm tổng giá trị dữ liệu từ các phần hình quạt đặc biệt (nửa hình tròn, 1/4 hình tròn)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        sub_cases = [
            (4, 25, 2, 50, 25),  # 1/4 va 1/2 -> con lai 25%
            (5, 20, 2, 50, 30),  # 1/5 va 1/2 -> con lai 30%
            (4, 25, 5, 20, 55),  # 1/4 va 1/5 -> con lai 55%
        ]
        d1, p1, d2, p2, p3 = random.choice(sub_cases)
        k_mult = random.randint(4, 15)
        val3 = p3 * k_mult
        total = 100 * k_mult
        kq_str = str(total)

        ang1 = round(p1 * 3.6, 2)
        ang2 = round((p1 + p2) * 3.6, 2)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) circle (1.7cm);\n'
            '\\draw[line width=1pt] (0,0) -- (0:1.7cm);\n'
            '\\draw[line width=1pt] (0,0) -- (%s:1.7cm);\n'
            '\\draw[line width=1pt] (0,0) -- (%s:1.7cm);\n'
            '\\node at (%s:1.05cm) {$\\dfrac{1}{%s}$};\n'
            '\\node at (%s:1.05cm) {$\\dfrac{1}{%s}$};\n'
            '\\node at (%s:1.05cm) {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
        ) % (ang1, ang2, round(ang1 / 2, 2), d1, round((ang1 + ang2) / 2, 2), d2, round((ang2 + 360) / 2, 2), val3)

        noidungcauhoi = (
            'Trên một biểu đồ hình quạt tròn gồm $3$ hình quạt như hình vẽ, hình quạt thứ nhất có diện tích bằng $\\dfrac{1}{%s}$ hình tròn, '
            'hình quạt thứ hai có diện tích bằng $\\dfrac{1}{%s}$ hình tròn. Hình quạt thứ ba biểu diễn giá trị $%s$. '
            'Tính tổng giá trị của toàn bộ dữ liệu được biểu diễn trên hình tròn đó.\\\n'
            '%s'
            % (d1, d2, val3, tikz)
        )

        loigiai = (
            'Hình quạt thứ nhất ứng với $\\dfrac{1}{%s} \\cdot 100\\%% = %s\\%%$ hình tròn.\\\n'
            'Hình quạt thứ hai ứng với $\\dfrac{1}{%s} \\cdot 100\\%% = %s\\%%$ hình tròn.\\\n'
            'Tỉ lệ phần trăm ứng với hình quạt thứ ba là: $100\\%% - (%s\\%% + %s\\%%) = %s\\%%$.\\\n'
            'Tổng giá trị của toàn bộ dữ liệu trên hình tròn là: $%s : %s\\%% = %s : \\dfrac{%s}{100} = %s$.'
            % (d1, p1, d2, p2, p1, p2, p3, val3, p3, val3, p3, kq_str)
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
