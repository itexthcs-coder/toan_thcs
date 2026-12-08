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

def bt_dang4_p4_b1_c5_ds7(self):
    # Dạng 4: Thiết kế bộ tiêu chí phân loại dữ liệu hỗn hợp
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nam_sinh = randint(2012, 2014)
        so_tv = randint(3, 6)
        ma_buu_chinh = random.choice(['100000', '700000', '550000', '250000'])
        so_sao = randint(3, 5)
        hoc_luc = random.choice(['Tốt', 'Khá', 'Đạt'])
        mon_yeu_thich = random.choice(['Toán học', 'Ngữ văn', 'Khoa học tự nhiên', 'Tin học'])

        noidungcauhoi = (
            '''Một phiếu thông tin học sinh ghi nhận $6$ trường dữ liệu của một bạn học sinh lớp $7$ như sau:\\\\
(1) Năm sinh: $%s$;\\\\
(2) Môn học yêu thích nhất: %s;\\\\
(3) Mức độ xếp loại học tập: %s;\\\\
(4) Số thành viên trong gia đình: $%s$;\\\\
(5) Mã bưu chính nơi cư trú: $%s$;\\\\
(6) Đánh giá mức độ hài lòng về cơ sở vật chất của trường: $%s$ sao (thang từ $1$ sao đến $5$ sao).\\\\
a) Hãy phân chia $6$ trường dữ liệu trên vào bảng phân loại gồm $3$ nhóm: \\textit{Dữ liệu là số}; \\textit{Dữ liệu không là số có thể sắp thứ tự}; \\textit{Dữ liệu không là số không thể sắp thứ tự}.\\\\
b) Giải thích vì sao trường thông tin (5) được viết bằng các chữ số nhưng lại không xếp vào nhóm \\textit{Dữ liệu là số}.'''
            % (nam_sinh, mon_yeu_thich, hoc_luc, so_tv, ma_buu_chinh, so_sao)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Bảng phân loại $6$ trường dữ liệu:
\\begin{center}
\\begin{tabular}{|p{4.5cm}|p{8.5cm}|}
\\hline
\\textbf{Loại dữ liệu} & \\textbf{Các trường thông tin tương ứng} \\\\
\\hline
Dữ liệu là số (số liệu) & (1) Năm sinh ($%s$); (4) Số thành viên trong gia đình ($%s$) \\\\
\\hline
Dữ liệu không là số có thể sắp thứ tự & (3) Mức độ xếp loại học tập (%s); (6) Đánh giá mức độ hài lòng ($%s$ sao) \\\\
\\hline
Dữ liệu không là số không thể sắp thứ tự & (2) Môn học yêu thích nhất (%s); (5) Mã bưu chính nơi cư trú ($%s$) \\\\
\\hline
\\end{tabular}
\\end{center}
\\item Giải thích trường thông tin (5):\\\\
Mã bưu chính ($%s$) tuy được biểu diễn bằng các chữ số nhưng chỉ đóng vai trò là mã quy ước định danh cho một khu vực địa lí. Các con số này không biểu thị đại lượng đo lường hay số đếm, không có ý nghĩa khi thực hiện các phép tính số học hay so sánh lớn bé nên thuộc nhóm dữ liệu không là số (và không thể sắp thứ tự theo nghĩa đánh giá).
\\end{enumEX}'''
            % (nam_sinh, so_tv, hoc_luc, so_sao, mon_yeu_thich, ma_buu_chinh, ma_buu_chinh)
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
