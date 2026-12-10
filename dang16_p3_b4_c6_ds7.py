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
from mpl_toolkits.mplot3d import Axes3D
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

def bt_dang16_p3_b4_c6_ds7(self):
    def fmt_num(val):
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        return str(val).replace('.', ',')

    # Dạng 16: Bài toán chuyển động (cùng quãng đường, chênh lệch thời gian)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cap_v = [(40, 50), (45, 60), (50, 60), (40, 60), (48, 60), (50, 75)]
        v1, v2 = random.choice(cap_v)
        bcnn_v = math.lcm(v1, v2)
        k = random.randint(1, 4)
        quang_duong = bcnn_v * k
        t1 = quang_duong // v1
        t2 = quang_duong // v2
        # Đổi chênh lệch thời gian sang phút
        chenh_phut = (t1 - t2) * 60
        kq_str = fmt_num(quang_duong)

        tikz_diagram = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt] (0,0) -- (6.5,0);
\\fill (0,0) circle (1pt) node[below] {$A$};
\\fill (6.5,0) circle (1pt) node[below] {$B$};
\\draw[->, line width=1pt] (0.5,0.45) -- (5.8,0.45) node[midway, above] {Dự định: $v_1 = %s\\text{ km/h}$};
\\draw[->, line width=1pt, dashed] (0.5,-0.45) -- (5.8,-0.45) node[midway, below] {Thực tế: $v_2 = %s\\text{ km/h}$ (sớm hơn $%s$ phút)};
\\end{tikzpicture}
\\end{center}''' % (v1, v2, chenh_phut)

        noidungcauhoi = ('''Một ô tô dự định đi từ tỉnh A đến tỉnh B với vận tốc $%s\\text{ km/h}$. Thực tế, do đường thông thoáng nên xe đi với vận tốc $%s\\text{ km/h}$ và đến B sớm hơn dự định $%s\\text{ phút}$. Tính độ dài quãng đường AB (đơn vị: $\\text{km}$).%s'''
                         % (v1, v2, chenh_phut, tikz_diagram))

        loigiai = ('''Đổi $%s\\text{ phút} = %s\\text{ giờ}$.\\\\
Gọi thời gian ô tô đi dự định và thời gian đi thực tế lần lượt là $t_1$ và $t_2$ (giờ, $t_1 > t_2 > 0$).\\\\
Theo đề bài, xe đến B sớm hơn dự định $%s\\text{ giờ}$ nên $t_1 - t_2 = %s$.\\\\
Trên cùng một quãng đường AB, vận tốc và thời gian là hai đại lượng tỉ lệ nghịch nên ta có:\\\\
$%s \\cdot t_1 = %s \\cdot t_2 \\Rightarrow \\dfrac{t_1}{%s} = \\dfrac{t_2}{%s}$.\\\\
Rút gọn tỉ số và áp dụng tính chất của dãy tỉ số bằng nhau, ta tìm được:\\\\
$t_1 = %s\\text{ (giờ)}$ và $t_2 = %s\\text{ (giờ)}$.\\\\
Vậy độ dài quãng đường AB là: $S = %s \\cdot %s = %s\\text{ (km)}$.'''
                   % (chenh_phut, t1 - t2,
                      t1 - t2, t1 - t2,
                      v1, v2, v2, v1,
                      t1, t2,
                      v1, t1, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    # Xuất câu trắc nghiệm trả lời ngắn chuẩn @sa
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               str(dapan) +
               '\\loigiai{ \n' +
               str(loigiai) +
               '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
