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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D

def bt_dang6_p3_b1_c5_hh6(self):
    # Dạng 6: Tính số ô vuông ít nhất cần tô thêm để hình trên lưới có ĐÚNG 2 trục đối xứng vuông góc (TikZ)
    # Luoi 6x6 (step=0.5, tu 0 den 3.0), d_1: x=1.5, d_2: y=1.5
    cfg = random.choice(['c1', 'c2', 'c3', 'c4'])
    if cfg == 'c1':
        # 3 o o goc tren-trai (khong nam tren goc phan tu khac) -> can them 3*3 = 9 o
        cells = [(0.5, 2.0), (1.0, 2.0), (1.0, 2.5)]
        can_them = 9
        tong_o = 12
        giai_chi_tiet = 'Trong $3$ ô tô xám ban đầu ở góc phần tư thứ nhất (trên-trái), mỗi ô đều cần thêm $3$ ô đối xứng tương ứng ở ba góc phần tư còn lại để hình nhận đồng thời $d_1$ và $d_2$ làm trục đối xứng. Tổng số ô của hình hoàn chỉnh là $4 \\cdot 3 = 12$ ô, nên số ô ít nhất cần tô thêm là $12 - 3 = 9$ ô.'
    elif cfg == 'c2':
        # 4 o o tren-trai + 1 o da co san o vi tri doi xung tren-phai -> tong can 4*4 = 16, da co 5 -> them 11 o
        cells = [(0.0, 2.0), (0.5, 2.0), (0.5, 2.5), (1.0, 2.5), (2.5, 2.0)]
        # Kiem tra: (0.0,2.0) doi xung d_1 la (2.5,2.0)! Vay (0.0,2.0) va (2.5,2.0) chung 1 nhom 4!
        # Cac nhom doc lap (theo quy tac 4 goc phan tu):
        # 1) (0.0,2.0) -> can them (2.5,2.0)[co roi], (0.0,0.5), (2.5,0.5)
        # 2) (0.5,2.0) -> can 4 o (co 1 -> them 3)
        # 3) (0.5,2.5) -> can 4 o (co 1 -> them 3)
        # 4) (1.0,2.5) -> can 4 o (co 1 -> them 3)
        # Tong cong co 4 nhom * 4 = 16 o, da to 5 o -> can them 11 o!
        can_them = 11
        tong_o = 16
        giai_chi_tiet = 'Xét theo từng cặp đối xứng qua $d_1$ và $d_2$, mỗi ô nằm ở một góc phần tư đòi hỏi đủ $4$ ô ở bốn góc phần tư. Bốn ô ở phía trên-trái ứng với $4$ nhóm độc lập cần tổng cộng $4 \\cdot 4 = 16$ ô. Trong hình đã có sẵn $5$ ô (ô ngoài cùng bên phải đã đối xứng với ô ngoài cùng bên trái qua $d_1$). Vậy số ô cần tô thêm ít nhất là $16 - 5 = 11$ ô.'
    elif cfg == 'c3':
        # 2 o o tren-trai + 1 o o duoi-trai (doi xung ngang voi 1 trong 2 o tren-trai) + 1 o khac o duoi-phai
        cells = [(0.5, 2.0), (1.0, 2.5), (0.5, 0.5), (1.5, 0.0)]
        # Nhom:
        # 1) (0.5, 2.0) va (0.5, 0.5) doi xung nhau qua y=1.5! (vi 2.0 + 0.5 + 0.5 = 3.0) -> nhom 4 o, da co 2 -> them 2
        # 2) (1.0, 2.5) -> nhom 4 o, da co 1 -> them 3
        # 3) (1.5, 0.0) -> doi xung voi (1.0, 0.0) qua x=1.5! Ma (1.0, 0.0) va (1.0, 2.5) doi xung qua y=1.5!
        # WAIT: kiem tra (1.5, 0.0) doi xung voi (1.0, 2.5):
        # Truc x=1.5: doi xung cua x=1.0 (o [1.0,1.5]) la [1.5, 2.0], tuc x=1.5!
        # Truc y=1.5: doi xung cua y=2.5 (o [2.5,3.0]) la [0.0, 0.5], tuc y=0.0!
        # DUNG ROI! (1.5, 0.0) chinh la anh qua tam cua (1.0, 2.5)! Vay nhom 2 da co 2 o ((1.0,2.5) va (1.5,0.0)) -> them 2!
        # Tong so o can = 8, da co 4 -> can them 4 o!
        can_them = 4
        tong_o = 8
        giai_chi_tiet = 'Ta chia các ô đã tô thành từng bộ $4$ ô đối xứng nhau qua cả $d_1$ và $d_2$:\\\\- Bộ thứ nhất gồm hai ô ở phía trên và phía dưới $d_2$ đối xứng nhau qua $d_2$, cần tô thêm $2$ ô tương ứng bên phải $d_1$.\\\\- Bộ thứ hai gồm ô gần $d_1$ ở hàng trên cùng và ô ở hàng dưới cùng bên phải đối xứng qua giao điểm của $d_1, d_2$, cần tô thêm $2$ ô còn lại của bộ.\\\\Vậy số ô cần tô thêm ít nhất là $2 + 2 = 4$ ô.'
    else:
        # 3 o o tren-trai, khong co o nao trung nhau, hoac 4 o hinh chu L
        cells = [(0.0, 2.5), (0.5, 2.5), (0.5, 2.0), (1.0, 1.5)]
        # Tat ca 4 o thuoc 4 nhom khac nhau hoan toan! Can 16 - 4 = 12 o!
        can_them = 12
        tong_o = 16
        giai_chi_tiet = 'Cả $4$ ô đã tô đều nằm ở góc phần tư phía trên-trái và thuộc $4$ vị trí phân biệt. Để hình nhận cả $d_1$ và $d_2$ làm trục đối xứng, mỗi ô cần có $3$ ô đối xứng ở ba góc phần tư còn lại, tạo thành $4 \\cdot 4 = 16$ ô. Số ô cần tô thêm ít nhất là $16 - 4 = 12$ ô.'

    fills = ''.join([
        '\\fill[black!25] (%s,%s) rectangle (%s,%s);\n\\draw[line width=0.9pt] (%s,%s) rectangle (%s,%s);\n'
        % (x, y, x + 0.5, y + 0.5, x, y, x + 0.5, y + 0.5)
        for x, y in cells
    ])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.5cm, black!30, very thin] (0,0) grid (3.0,3.0);\n'
        '%s'
        '\\draw[line width=1.1pt, dashed] (1.5,-0.25)--(1.5,3.25) node[above] {$d_1$};\n'
        '\\draw[line width=1.1pt, dashed] (-0.25,1.5)--(3.25,1.5) node[right] {$d_2$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (fills)
    )

    kq_str = str(can_them)
    noidungcauhoi = (
        'Trên lưới ô vuông kích thước $6 \\times 6$ ô, cho hai đường thẳng vuông góc $d_1, d_2$ và một số ô vuông nhỏ đã được tô xám (như hình vẽ). Cần tô xám thêm ít nhất bao nhiêu ô vuông nhỏ nữa để thu được một hình hoàn chỉnh nhận đồng thời cả $d_1$ và $d_2$ làm trục đối xứng?\n%s'
        % (tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    loigiai = (
        '%s\\\\Vậy đáp án là $%s$.'
        % (giai_chi_tiet, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
