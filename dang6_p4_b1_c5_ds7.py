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

def bt_dang6_p4_b1_c5_ds7(self):
    # Dạng 6: Tính toán và đề xuất cỡ mẫu tỉ lệ (Chọn mẫu phân tầng đơn giản)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_so = random.choice([
            (40, 35, 45, 24),
            (36, 42, 42, 20),
            (45, 40, 35, 24),
            (30, 40, 50, 24)
        ])
        nA, nB, nC, mau = bo_so
        tong = nA + nB + nC
        kA = (nA * mau) // tong
        kB = (nB * mau) // tong
        kC = (nC * mau) // tong

        noidungcauhoi = (
            '''Khối lớp $7$ của một trường THCS gồm ba lớp: lớp $7A$ có $%s$ học sinh, lớp $7B$ có $%s$ học sinh và lớp $7C$ có $%s$ học sinh. Nhà trường muốn chọn ra một nhóm đại diện gồm $%s$ học sinh của khối $7$ để khảo sát về thời gian tự học ở nhà sao cho số học sinh được chọn ở mỗi lớp tỉ lệ thuận với sĩ số của lớp đó.\\\\
a) Tính số học sinh cần chọn ở mỗi lớp $7A$, $7B$, $7C$.\\\\
b) Đề xuất một cách chọn ngẫu nhiên cụ thể để đảm bảo tính khách quan và đại diện cho từng lớp.'''
            % (nA, nB, nC, mau)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Tổng số học sinh của cả khối lớp $7$ là: $%s + %s + %s = %s$ (học sinh).\\\\
Vì số học sinh được chọn tỉ lệ thuận với sĩ số từng lớp nên ta có:\\\\
- Số học sinh cần chọn ở lớp $7A$ là: $%s \\cdot \\dfrac{%s}{%s} = %s$ (học sinh).\\\\
- Số học sinh cần chọn ở lớp $7B$ là: $%s \\cdot \\dfrac{%s}{%s} = %s$ (học sinh).\\\\
- Số học sinh cần chọn ở lớp $7C$ là: $%s \\cdot \\dfrac{%s}{%s} = %s$ (học sinh).
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|}
\\hline
Lớp & $7A$ & $7B$ & $7C$ & Tổng \\\\
\\hline
Sĩ số & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
Số học sinh được chọn & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\item Cách chọn ngẫu nhiên cụ thể:\\\\
Ở mỗi lớp, đánh số thứ tự học sinh theo danh sách lớp (từ $1$ đến hết sĩ số của lớp), viết các số đó vào các phiếu giống hệt nhau, bỏ vào hộp kín, xóc đều rồi bốc thăm ngẫu nhiên đúng số lượng học sinh tương ứng của từng lớp ($%s$ bạn ở lớp $7A$, $%s$ bạn ở lớp $7B$ và $%s$ bạn ở lớp $7C$).
\\end{enumEX}'''
            % (
                nA, nB, nC, tong,
                mau, nA, tong, kA,
                mau, nB, tong, kB,
                mau, nC, tong, kC,
                nA, nB, nC, tong,
                kA, kB, kC, mau,
                kA, kB, kC
            )
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + '\n'
        '\\loigiai{\n' + str(loigiai) + '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content
