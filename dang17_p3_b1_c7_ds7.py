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

def bt_dang17_p3_b1_c7_ds7(self):
    # Dạng 17: Bài toán kinh doanh (tính lợi nhuận theo doanh thu và chi phí biến đổi)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            cp_codinh = randint(10, 25)
            cp_donvi = Decimal(choice([15, 20, 25, 30])) / Decimal(100)
            gia_ban = cp_donvi + Decimal(choice([20, 25, 30, 40])) / Decimal(100)
            lai_donvi = gia_ban - cp_donvi
            x_sp = randint(80, 200)
            kq = lai_donvi * Decimal(x_sp) - Decimal(cp_codinh)
            if kq > 5 and kq == int(kq) and -999 < int(kq) < 9999:
                break

        str_cp_dv = str(cp_donvi).replace('.', ',')
        str_gia = str(gia_ban).replace('.', ',')
        str_lai_dv = str(lai_donvi).replace('.', ',')
        kq_str = str(int(kq))

        bang_kd = ('''\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Khoản mục tài chính} & \\textbf{Giá trị} \\\\
\\hline
Chi phí cố định hằng tháng & $%s$ triệu đồng \\\\
\\hline
Chi phí nguyên vật liệu mỗi sản phẩm & $%s$ triệu đồng \\\\
\\hline
Giá bán mỗi sản phẩm & $%s$ triệu đồng \\\\
\\hline
\\end{tabular}
\\end{center}''' % (cp_codinh, str_cp_dv, str_gia))

        noidungcauhoi = ('''Số liệu sản xuất kinh doanh trong tháng của một xưởng thủ công được tổng hợp trong bảng sau:%sGọi $x$ là số sản phẩm xưởng sản xuất và bán hết trong tháng ($x > 60$). Tính lợi nhuận (đơn vị: triệu đồng) của xưởng khi bán được $x = %s$ sản phẩm.'''
                         % (bang_kd, x_sp))

        loigiai = ('''Tổng doanh thu khi bán $x$ sản phẩm là $%sx$ (triệu đồng).\\\\
Tổng chi phí sản xuất $x$ sản phẩm là $%s + %sx$ (triệu đồng).\\\\
Biểu thức biểu thị lợi nhuận của xưởng là:\\\\
$L = %sx - (%s + %sx) = %sx - %s$ (triệu đồng).\\\\
Thay $x = %s$ vào biểu thức $L$, ta được:\\\\
$L = %s \\cdot %s - %s = %s$ (triệu đồng).'''
                   % (str_gia, cp_codinh, str_cp_dv,
                      str_gia, cp_codinh, str_cp_dv, str_lai_dv, cp_codinh,
                      x_sp, str_lai_dv, x_sp, cp_codinh, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
