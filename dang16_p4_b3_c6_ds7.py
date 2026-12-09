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

def bt_dang16_p4_b3_c6_ds7(self):
    # Dạng 16: Bài toán hợp kim và pha chế nguyên liệu theo tỉ lệ khối lượng (Lĩnh vực Hóa học - Luyện kim)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_hop_kim = [
            (3, 4, 13, 20),
            (2, 3, 15, 20),
            (3, 5, 12, 20),
            (2, 5, 13, 20),
            (4, 5, 11, 20)
        ]
        n_tl, k_tl, d_tl, tong_tl = random.choice(bo_hop_kim)
        he_so = Decimal(random.choice(['5.5', '6.5', '7.5', '8.5', '9.5', '10.5', '12.5']))
        tong_kl = he_so * Decimal(tong_tl)
        kl_niken = he_so * Decimal(n_tl)
        kl_kem = he_so * Decimal(k_tl)
        kl_dong = he_so * Decimal(d_tl)

        s_tong = fmt_vn(tong_kl)
        s_hs = fmt_vn(he_so)
        s_niken = fmt_vn(kl_niken)
        s_kem = fmt_vn(kl_kem)
        s_dong = fmt_vn(kl_dong)

        noidungcauhoi = ('''Đồng bạch là một loại hợp kim của niken, kẽm và đồng có khối lượng tỉ lệ thuận với $%s; %s$ và $%s$. Hỏi cần bao nhiêu kilôgam mỗi loại kim loại trên để sản xuất được $%s\\text{ kg}$ đồng bạch?\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Thành phần kim loại & Niken & Kẽm & Đồng \\\\
\\hline
Tỉ lệ khối lượng & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (n_tl, k_tl, d_tl, s_tong, n_tl, k_tl, d_tl))

        loigiai = ('''Gọi khối lượng niken, kẽm và đồng cần dùng lần lượt là $x, y, z$ ($\\text{kg}$, $x, y, z > 0$).\\\\
Vì tổng khối lượng đồng bạch sản xuất được là $%s\\text{ kg}$ nên $x + y + z = %s$.\\\\
Theo đề bài, khối lượng của niken, kẽm và đồng tỉ lệ thuận với $%s; %s; %s$ nên ta có:\\\\
$$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s}$$
Áp dụng tính chất của dãy tỉ số bằng nhau, ta được:\\\\
$$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s} = \\dfrac{x + y + z}{%s + %s + %s} = \\dfrac{%s}{%s} = %s$$
Suy ra:\\\\
$x = %s \\cdot %s = %s\\text{ (kg)}$;\\\\
$y = %s \\cdot %s = %s\\text{ (kg)}$;\\\\
$z = %s \\cdot %s = %s\\text{ (kg)}$.\\\\
Vậy để sản xuất được $%s\\text{ kg}$ đồng bạch cần dùng $%s\\text{ kg}$ niken, $%s\\text{ kg}$ kẽm và $%s\\text{ kg}$ đồng.''' % (
            s_tong, s_tong,
            n_tl, k_tl, d_tl,
            n_tl, k_tl, d_tl,
            n_tl, k_tl, d_tl, n_tl, k_tl, d_tl, s_tong, tong_tl, s_hs,
            s_hs, n_tl, s_niken,
            s_hs, k_tl, s_kem,
            s_hs, d_tl, s_dong,
            s_tong, s_niken, s_kem, s_dong
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
