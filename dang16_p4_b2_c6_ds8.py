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


def bt_dang16_p4_b2_c6_ds8(self):
    # Dạng 16: Hình học & Quy hoạch đô thị - Bài toán mở rộng diện tích và tỉ lệ khu đất hình chữ nhật
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        rong = random.choice([12, 15, 16, 18, 20, 24, 25, 30])
        dai = rong + random.choice([6, 8, 10, 12, 15, 18, 20])
        x_val = random.choice([4, 5, 6, 8, 10, 12, 15])
        rong_moi = rong + x_val
        dai_moi = dai + x_val
        dt_cu = rong * dai
        dt_moi = rong_moi * dai_moi
        ti_so_canh = Rational(rong_moi, dai_moi)
        ti_so_dt = Rational(dt_cu, dt_moi)

        ratio_pool = [(2, 3), (3, 4), (3, 5), (4, 5), (5, 6)]
        if ti_so_canh.q <= 12 and random.choice([True, False]):
            p_tk, q_tk = int(ti_so_canh.p), int(ti_so_canh.q)
        else:
            other_ratios = [r for r in ratio_pool if Rational(r[0], r[1]) != ti_so_canh]
            p_tk, q_tk = random.choice(other_ratios)
        target_ratio = Rational(p_tk, q_tk)
        if ti_so_canh == target_ratio:
            ket_luan = 'Vì tỉ số giữa chiều rộng và chiều dài mới bằng $\\dfrac{%s}{%s}$ nên khu vui chơi mới đạt tỉ lệ thiết kế $%s : %s$.' % (p_tk, q_tk, p_tk, q_tk)
        else:
            ket_luan = 'Vì tỉ số giữa chiều rộng và chiều dài mới bằng $%s \\neq \\dfrac{%s}{%s}$ nên khu vui chơi mới không đạt tỉ lệ thiết kế $%s : %s$.' % (latex(ti_so_canh), p_tk, q_tk, p_tk, q_tk)

        noidungcauhoi = ('Một khu vui chơi thiếu nhi có dạng hình chữ nhật với chiều rộng $%s\\text{ m}$ và chiều dài $%s\\text{ m}$. Ban quản lí dự kiến mở rộng khu vui chơi bằng cách tăng thêm cả chiều rộng và chiều dài cùng một độ dài $x\\ (\\text{m})$ ($x > 0$).\\\\\n'
                         'a) Viết các phân thức biểu thị tỉ số giữa chiều rộng và chiều dài của khu vui chơi mới; tỉ số giữa diện tích khu vui chơi ban đầu và diện tích khu vui chơi mới.\\\\\n'
                         'b) Tính giá trị của hai phân thức trên khi $x = %s\\ (\\text{m})$ và cho biết khi đó khu vui chơi mới có đạt tỉ lệ thiết kế $%s : %s$ hay không.'
                         % (rong, dai, x_val, p_tk, q_tk))

        loigiai = ('\\begin{enumEX}[a)]{1}\n'
                   '\\item Khi tăng mỗi cạnh thêm $x\\ (\\text{m})$, chiều rộng và chiều dài mới của khu vui chơi lần lượt là $(%s + x)\\text{ m}$ và $(%s + x)\\text{ m}$.\\\\\n'
                   '- Phân thức biểu thị tỉ số giữa chiều rộng và chiều dài của khu vui chơi mới là $\\dfrac{%s + x}{%s + x}$.\\\\\n'
                   '- Diện tích khu vui chơi ban đầu là $%s \\cdot %s = %s\\ (\\text{m}^2)$, diện tích mới là $(%s + x)(%s + x)\\ (\\text{m}^2)$.\\\\\n'
                   'Phân thức biểu thị tỉ số giữa diện tích ban đầu và diện tích mới là $\\dfrac{%s}{(%s + x)(%s + x)}$.\n'
                   '\\item Thay $x = %s$ vào hai phân thức trên, ta được:\\\\\n'
                   '- Tỉ số giữa chiều rộng và chiều dài mới là $\\dfrac{%s + %s}{%s + %s} = \\dfrac{%s}{%s} = %s$.\\\\\n'
                   '- Tỉ số giữa diện tích ban đầu và diện tích mới là $\\dfrac{%s}{(%s + %s)(%s + %s)} = \\dfrac{%s}{%s} = %s$.\\\\\n'
                   '%s\n'
                   '\\end{enumEX}'
                   % (rong, dai, rong, dai, rong, dai, dt_cu, rong, dai, dt_cu, rong, dai,
                      x_val, rong, x_val, dai, x_val, rong_moi, dai_moi, latex(ti_so_canh),
                      dt_cu, rong, x_val, dai, x_val, dt_cu, dt_moi, latex(ti_so_dt),
                      ket_luan))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
