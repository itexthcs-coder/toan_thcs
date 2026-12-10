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

def bt_dang12_p3_b4_c6_ds7(self):
    def fmt_num(val):
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        return str(val).replace('.', ',')

    # Dạng 12: Bài toán hình chữ nhật có diện tích không đổi (thay đổi kích thước)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            rong_dau = random.randint(6, 15)
            dai_dau = random.randint(rong_dau + 4, 28)
            giam_rong = random.randint(2, 4)
            rong_sau = rong_dau - giam_rong
            if rong_sau <= 2:
                continue
            S = dai_dau * rong_dau
            if S % rong_sau == 0:
                dai_sau = S // rong_sau
                tang_dai = dai_sau - dai_dau
                kq_str = fmt_num(rong_dau)
                if tang_dai > 0 and len(kq_str) <= 4:
                    break

        tikz_diagram = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]
\\draw[line width=1pt] (0,0) rectangle (3.6,2.0);
\\draw[line width=1pt, dashed] (0,0) rectangle (4.5,1.6);
\\fill (0,0) circle (1pt);
\\fill (3.6,0) circle (1pt);
\\fill (3.6,2.0) circle (1pt);
\\fill (0,2.0) circle (1pt);
\\node[above] at (1.8,2.0) {Dài ban đầu};
\\node[left] at (0,1.0) {Rộng ban đầu};
\\node[below] at (2.25,0) {Dài lúc sau ($+%s$ cm)};
\\end{tikzpicture}
\\end{center}''' % (tang_dai)

        noidungcauhoi = ('''Một hình chữ nhật có diện tích không đổi bằng $%s\\text{ cm}^2$. Nếu tăng chiều dài thêm $%s\\text{ cm}$ thì chiều rộng giảm đi $%s\\text{ cm}$. Tính chiều rộng ban đầu của hình chữ nhật đó (đơn vị: $\\text{cm}$).%s'''
                         % (S, tang_dai, giam_rong, tikz_diagram))

        loigiai = ('''Gọi chiều rộng ban đầu và chiều rộng lúc sau của hình chữ nhật lần lượt là $r_1$ và $r_2$ ($\\text{cm}$, $r_1 > r_2 > 0$).\\\\
Vì diện tích hình chữ nhật không đổi bằng $%s\\text{ cm}^2$ nên chiều dài và chiều rộng là hai đại lượng tỉ lệ nghịch.\\\\
Theo đề bài, khi chiều dài tăng thêm $%s\\text{ cm}$ thì chiều rộng giảm đi $%s\\text{ cm}$, tức là $r_1 - r_2 = %s$.\\\\
Tỉ số giữa chiều rộng lúc sau và chiều rộng ban đầu bằng nghịch đảo tỉ số giữa chiều dài lúc sau ($d_2$) và chiều dài ban đầu ($d_1$):\\\\
$\\dfrac{r_2}{r_1} = \\dfrac{d_1}{d_2} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Suy ra $\\dfrac{r_1}{%s} = \\dfrac{r_2}{%s} = \\dfrac{r_1 - r_2}{%s - %s} = \\dfrac{%s}{%s} = %s$.\\\\
Do đó chiều rộng ban đầu của hình chữ nhật là: $r_1 = %s \\cdot %s = %s\\text{ (cm)}$.\\\\
Vậy chiều rộng ban đầu là $%s\\text{ cm}$.'''
                   % (S, tang_dai, giam_rong, giam_rong,
                      dai_dau, dai_sau, rong_sau // math.gcd(rong_sau, rong_dau), rong_dau // math.gcd(rong_sau, rong_dau),
                      rong_dau // math.gcd(rong_sau, rong_dau), rong_sau // math.gcd(rong_sau, rong_dau),
                      rong_dau // math.gcd(rong_sau, rong_dau), rong_sau // math.gcd(rong_sau, rong_dau),
                      giam_rong, (rong_dau - rong_sau) // math.gcd(rong_sau, rong_dau), math.gcd(rong_sau, rong_dau),
                      rong_dau // math.gcd(rong_sau, rong_dau), math.gcd(rong_sau, rong_dau), rong_dau, kq_str))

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
