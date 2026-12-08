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

def bt_dang2_p3_b2_c5_ds7(self):
    # Dạng 2: Tìm số hình quạt nhỏ được tô màu trên biểu đồ chia đều
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cases = [
            (20, 5, 3, 5, 3, 5),   # 60% = 12 quat, 12 * 3/8 = 4,5
            (20, 5, 3, 5, 1, 3),   # 60% = 12 quat, 12 * 1/4 = 3
            (20, 5, 4, 5, 3, 5),   # 80% = 16 quat, 16 * 3/8 = 6
            (20, 5, 3, 4, 2, 3),   # 75% = 15 quat, 15 * 2/5 = 6
            (25, 4, 3, 5, 1, 2),   # 60% = 15 quat, 15 * 1/3 = 5
            (20, 5, 7, 10, 1, 3),  # 70% = 14 quat, 14 * 1/4 = 3,5
        ]
        n_quat, pct_each, num_f, den_f, r1, r2 = random.choice(cases)
        total_pct = int(100 * num_f // den_f)
        total_quat = total_pct // pct_each
        val = Fraction(total_quat * r1, r2)
        if val.denominator == 1:
            kq_str = str(val.numerator)
        else:
            kq_str = str(float(val)).replace('.', ',')

        noidungcauhoi = (
            'Một biểu đồ hình quạt tròn được chia sẵn thành $%s$ hình quạt nhỏ bằng nhau, mỗi hình quạt ứng với $%s\\%%$. '
            'Để biểu diễn hai đối tượng $M$ và $N$ có tỉ số giá trị là $%s : %s$ và tổng tỉ lệ của cả hai đối tượng chiếm đúng '
            '$\\dfrac{%s}{%s}$ cả hình tròn, cần tô màu bao nhiêu hình quạt nhỏ cho đối tượng $M$?'
            % (n_quat, pct_each, r1, r2, num_f, den_f)
        )

        loigiai = (
            'Cả hình tròn ứng với $100\\%%$, nên tổng tỉ lệ phần trăm của hai đối tượng $M$ và $N$ là: '
            '$\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\n'
            'Vì mỗi hình quạt nhỏ ứng với $%s\\%%$ nên tổng số hình quạt nhỏ biểu diễn cho cả hai đối tượng $M$ và $N$ là: '
            '$%s\\%% : %s\\%% = %s$ (hình quạt).\\\n'
            'Tỉ số giá trị của $M$ và $N$ là $%s : %s$ nên số hình quạt nhỏ cần tô màu cho đối tượng $M$ là: '
            '$%s \\cdot \\dfrac{%s}{%s + %s} = %s$ (hình quạt).'
            % (num_f, den_f, total_pct, pct_each, total_pct, pct_each, total_quat, r1, r2, total_quat, r1, r1, r2, kq_str)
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
