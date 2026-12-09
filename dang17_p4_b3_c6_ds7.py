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

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f') if '.' in format(val, 'f') else format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)

def bt_dang17_p4_b3_c6_ds7(self):
    # Dạng 17: Bài toán chia lợi nhuận kinh doanh theo vốn góp (Lĩnh vực Tài chính - Kinh tế)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_von = [
            (120, 150, 180, 30, 4, 5, 6),
            (100, 150, 200, 50, 2, 3, 4),
            (160, 200, 240, 40, 4, 5, 6),
            (150, 200, 250, 50, 3, 4, 5),
            (120, 160, 200, 40, 3, 4, 5)
        ]
        v1, v2, v3, ucln, r1, r2, r3 = random.choice(bo_von)
        k = random.randint(5, 12)
        tong_lai = k * (r1 + r2 + r3)
        l1, l2, l3 = k * r1, k * r2, k * r3

        noidungcauhoi = ('''Ba nhà đầu tư góp vốn mở một cửa hàng kinh doanh với số tiền lần lượt là $%s$ triệu đồng, $%s$ triệu đồng và $%s$ triệu đồng. Sau một năm hoạt động, cửa hàng thu được khoản lợi nhuận là $%s$ triệu đồng. Biết tiền lãi được chia tỉ lệ thuận với số vốn đã góp, hãy tính số tiền lãi mỗi nhà đầu tư nhận được.\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Nhà đầu tư & Người thứ nhất & Người thứ hai & Người thứ ba \\\\
\\hline
Số vốn góp (triệu đồng) & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (v1, v2, v3, tong_lai, v1, v2, v3))

        loigiai = ('''Gọi số tiền lãi của ba nhà đầu tư nhận được lần lượt là $x, y, z$ (triệu đồng, $x, y, z > 0$).\\\\
Vì tổng lợi nhuận thu được là $%s$ triệu đồng nên $x + y + z = %s$.\\\\
Vì tiền lãi được chia tỉ lệ thuận với số vốn đã góp nên ta có:\\\\
$$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s}$$
Chia cả ba mẫu số cho $%s$, ta được dãy tỉ số bằng nhau tối giản:\\\\
$$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s}$$
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s} = \\dfrac{x + y + z}{%s + %s + %s} = \\dfrac{%s}{%s} = %s$$
Suy ra:\\\\
$x = %s \\cdot %s = %s$ (triệu đồng);\\\\
$y = %s \\cdot %s = %s$ (triệu đồng);\\\\
$z = %s \\cdot %s = %s$ (triệu đồng).\\\\
Vậy số tiền lãi mỗi nhà đầu tư nhận được lần lượt là $%s$ triệu đồng, $%s$ triệu đồng và $%s$ triệu đồng.''' % (
            tong_lai, tong_lai,
            v1, v2, v3,
            ucln,
            r1, r2, r3,
            r1, r2, r3, r1, r2, r3, tong_lai, r1 + r2 + r3, k,
            k, r1, l1,
            k, r2, l2,
            k, r3, l3,
            l1, l2, l3
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
