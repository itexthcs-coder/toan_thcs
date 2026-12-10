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

def bt_dang11_p4_b1_c1_ds7(self):
    # Dạng 11: Tìm chữ số chưa biết trong bất đẳng thức số thập phân hữu tỉ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nguyen = random.choice([2, 3, 4, 5])
        phan_muoi = random.choice([3, 4, 5, 6])
        c1 = random.choice([2, 3])
        c2 = c1 + 1
        d_giua = random.choice([4, 5, 6])
        
        tap_sao = list(range(0, c1))
        sao_str = "; ".join([str(k) for k in tap_sao])
        
        noidungcauhoi = ("""Tìm tất cả các chữ số thích hợp thay vào dấu $*$ (hai dấu $*$ biểu thị cùng một chữ số) để thỏa mãn thứ tự sắp xếp sau:\\\\
$$-%s,%s*8 > -%s,%s%s%s > -%s,%s%s*$$"""
                         % (nguyen, phan_muoi, nguyen, phan_muoi, c1, d_giua, nguyen, phan_muoi, c2))
        
        loigiai = ("""Lấy số đối của các số hữu tỉ âm trong dãy bất đẳng thức, chiều của bất đẳng thức đổi ngược lại:\\\\
$%s,%s*8 < %s,%s%s%s < %s,%s%s*$ (với $* \\in \\{0; 1; 2; 3; 4; 5; 6; 7; 8; 9\\}$).\\\\
- Xét điều kiện thứ nhất: $%s,%s*8 < %s,%s%s%s$.\\\\
Vì phần nguyên và chữ số hàng phần mười bằng nhau nên ta so sánh hàng phần trăm: $* \\le %s$.\\\\
Nếu $* = %s$ thì $%s,%s%s8 > %s,%s%s%s$ (do $8 > %s$), không thỏa mãn.\\\\
Do đó $* < %s$, suy ra $* \\in \\{%s\\}$.\\\\
- Xét điều kiện thứ hai: $%s,%s%s%s < %s,%s%s*$.\\\\
Vì chữ số hàng phần trăm là $%s < %s$ nên điều kiện này luôn đúng với mọi chữ số $*$.\\\\
Kết hợp cả hai điều kiện, chữ số $*$ cần tìm thuộc tập hợp $\\{%s\\}$."""
                   % (nguyen, phan_muoi, nguyen, phan_muoi, c1, d_giua, nguyen, phan_muoi, c2,
                      nguyen, phan_muoi, nguyen, phan_muoi, c1, d_giua, c1,
                      c1, nguyen, phan_muoi, c1, nguyen, phan_muoi, c1, d_giua, d_giua,
                      c1, sao_str,
                      nguyen, phan_muoi, c1, d_giua, nguyen, phan_muoi, c2,
                      c1, c2, sao_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
