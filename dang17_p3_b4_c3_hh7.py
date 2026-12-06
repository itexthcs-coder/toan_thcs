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

def bt_dang17_p3_b4_c3_hh7(self):
    # Dạng 17 (Ứng dụng thực tế): Tính góc của thanh giằng ngang trên thang chữ A
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    g_san = random.randint(65, 78)
    if dang == '1':
        kq_str = str(g_san)
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (S) at (2.5,2.8);\n"
            "\\coordinate (A) at (1.2,0);\n"
            "\\coordinate (B) at (3.8,0);\n"
            "\\coordinate (M) at ($(S)!0.5!(A)$);\n"
            "\\coordinate (N) at ($(S)!0.5!(B)$);\n"
            "\\draw[line width=1pt] (0,0)--(5,0) node[right] {Mặt sàn};\n"
            "\\draw[line width=1pt] (A)--(S)--(B);\n"
            "\\draw[line width=1pt] (M)--(N);\n"
            "\\fill (S) circle (1pt) node[above] {$S$};\n"
            "\\fill (A) circle (1pt) node[below] {$A$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\fill (M) circle (1pt) node[left] {$M$};\n"
            "\\fill (N) circle (1pt) node[right] {$N$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        noidungcauhoi = (
            "Một chiếc thang chữ $A$ khi mở ra đứng vững trên mặt sàn phẳng thì hai chân thang $SA, SB$ tạo với mặt sàn hai góc bằng nhau và bằng $%s^\\circ$. "
            "Ở chính giữa thang có một thanh giằng ngang $MN$ đặt song song với mặt sàn để cố định thang. "
            "Hỏi góc nhọn tạo bởi thanh giằng ngang $MN$ và mỗi chân thang có số đo bằng bao nhiêu độ?\n%s"
            % (g_san, hinh_ve)
        )
        loigiai = (
            "Vì thanh giằng ngang $MN$ đặt song song với mặt sàn $AB$ ($MN // AB$) nên góc nhọn tạo bởi thanh giằng ngang $MN$ với chân thang $SA$ "
            "(tức là góc $\\widehat{SMN}$) và góc tạo bởi chân thang $SA$ với mặt sàn (góc $\\widehat{SAB}$) là hai góc đồng vị.\\\\*"
            "Theo định lí một đường thẳng cắt hai đường thẳng song song thì hai góc đồng vị bằng nhau, ta có:\\\\*"
            "$\\widehat{SMN} = \\widehat{SAB} = %s^\\circ$.\\\\*"
            "Tương tự, góc nhọn tạo bởi thanh giằng ngang $MN$ và chân thang $SB$ cũng bằng $%s^\\circ$."
            % (g_san, kq_str)
        )
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    else:
        g_tu = 180 - g_san
        kq_str = str(g_tu)
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (S) at (2.5,2.8);\n"
            "\\coordinate (A) at (1.2,0);\n"
            "\\coordinate (B) at (3.8,0);\n"
            "\\coordinate (M) at ($(S)!0.5!(A)$);\n"
            "\\coordinate (N) at ($(S)!0.5!(B)$);\n"
            "\\draw[line width=1pt] (0,0)--(5,0) node[right] {Mặt sàn};\n"
            "\\draw[line width=1pt] (A)--(S)--(B);\n"
            "\\draw[line width=1pt] (M)--(N);\n"
            "\\fill (S) circle (1pt) node[above] {$S$};\n"
            "\\fill (A) circle (1pt) node[below] {$A$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\fill (M) circle (1pt) node[left] {$M$};\n"
            "\\fill (N) circle (1pt) node[right] {$N$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        noidungcauhoi = (
            "Một chiếc thang chữ $A$ khi mở ra đứng vững trên mặt sàn phẳng thì hai chân thang $SA, SB$ tạo với mặt sàn hai góc bằng nhau và bằng $%s^\\circ$. "
            "Ở chính giữa thang có một thanh giằng ngang $MN$ đặt song song với mặt sàn để cố định thang. "
            "Hỏi góc tù $\\widehat{AMN}$ tạo bởi thanh giằng ngang $MN$ và phần dưới chân thang $MA$ có số đo bằng bao nhiêu độ?\n%s"
            % (g_san, hinh_ve)
        )
        loigiai = (
            "Vì thanh giằng ngang $MN$ song song với mặt sàn $AB$ ($MN // AB$) nên $\\widehat{AMN}$ và $\\widehat{MAB}$ là hai góc trong cùng phía.\\\\*"
            "Theo định lí tính chất của hai đường thẳng song song, hai góc trong cùng phía bù nhau nên:\\\\*"
            "$\\widehat{AMN} + \\widehat{MAB} = 180^\\circ \\Rightarrow \\widehat{AMN} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Vậy số đo góc tù $\\widehat{AMN}$ bằng $%s^\\circ$."
            % (g_san, g_tu, kq_str)
        )
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
