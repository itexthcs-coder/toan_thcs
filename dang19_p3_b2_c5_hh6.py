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

def bt_dang19_p3_b2_c5_hh6(self):
    # Dạng 19: Bài toán thực tế quy hoạch quảng trường chữ nhật với 2 lối đi chữ thập qua tâm đối xứng O (TikZ)
    w = random.choice([2, 4])
    sub_a = random.choice([7, 8, 9, 10, 11, 12, 13, 14])
    sub_b = random.choice([4, 5, 6, 7, 8, 9])
    while sub_b >= sub_a:
        sub_b = 5
    a = 2 * sub_a + w
    b = 2 * sub_b + w
    one_bed = sub_a * sub_b
    kq_str = str(one_bed)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\fill[black!15] (-2.2,-1.3) rectangle (-0.38,-0.38);\n'
        '\\fill[black!15] (0.38,-1.3) rectangle (2.2,-0.38);\n'
        '\\fill[black!15] (-2.2,0.38) rectangle (-0.38,1.3);\n'
        '\\fill[black!15] (0.38,0.38) rectangle (2.2,1.3);\n'
        '\\draw[line width=1pt] (-2.2,-1.3) rectangle (2.2,1.3);\n'
        '\\draw[line width=0.8pt] (-2.2,0.38)--(-0.38,0.38)--(-0.38,1.3) (0.38,1.3)--(0.38,0.38)--(2.2,0.38) (2.2,-0.38)--(0.38,-0.38)--(0.38,-1.3) (-0.38,-1.3)--(-0.38,-0.38)--(-2.2,-0.38);\n'
        '\\fill (0,0) circle (1.3pt) node[above right=1pt] {$O$};\n'
        '\\draw[<->, thin] (-2.2,1.65)--(2.2,1.65) node[midway, above] {$%s\\text{ m}$};\n'
        '\\draw[<->, thin] (-2.55,-1.3)--(-2.55,1.3) node[midway, left] {$%s\\text{ m}$};\n'
        '\\draw[<->, thin] (-0.38,-1.55)--(0.38,-1.55) node[midway, below] {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a, b, w)
    )

    noidungcauhoi = (
        'Một công viên nhỏ hình chữ nhật có chiều dài $%s\\text{ m}$, chiều rộng $%s\\text{ m}$ và tâm đối xứng $O$ ở chính giữa. Ban quản lí làm hai lối đi thẳng vuông góc với nhau đều đi qua tâm $O$ và đều có bề rộng $%s\\text{ m}$, chia phần đất còn lại thành $4$ bồn hoa hình chữ nhật bằng nhau đối xứng quanh tâm $O$ (như hình vẽ). Diện tích của mỗi bồn hoa bằng bao nhiêu mét vuông?\n%s'
        % (a, b, w, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Do tính đối xứng qua tâm $O$ và qua hai đường chính giữa lối đi, $4$ bồn hoa hình chữ nhật có kích thước hoàn toàn bằng nhau:\\\\'
        '- Chiều dài mỗi bồn hoa là: $\\dfrac{%s - %s}{2} = %s\\text{ (m)}$.\\\\'
        '- Chiều rộng mỗi bồn hoa là: $\\dfrac{%s - %s}{2} = %s\\text{ (m)}$.\\\\'
        'Vậy diện tích của mỗi bồn hoa là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (a, w, sub_a, b, w, sub_b, sub_a, sub_b, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
