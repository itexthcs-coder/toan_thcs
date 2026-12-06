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

def bt_dang2_p3_b3_c3_hh7(self):
    # Dạng 2: Tìm số đo góc tạo bởi đường gấp khúc nằm giữa hai đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g1 = random.randint(120, 145)
        g2 = random.randint(125, 148)
        bu1 = 180 - g1
        bu2 = 180 - g2
        kq = bu1 + bu2
        kq_str = str(kq)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (a1) at (0,3);\n'
            '\\coordinate (a2) at (6,3);\n'
            '\\coordinate (b1) at (0,0);\n'
            '\\coordinate (b2) at (6,0);\n'
            '\\coordinate (A) at (3.5,3);\n'
            '\\coordinate (B) at (3.7,0);\n'
            '\\coordinate (C) at (2.1,1.5);\n'
            '\\draw[line width=1pt] (a1)--(a2) (b1)--(b2) (A)--(C)--(B);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[left] {$C$};\n'
            '\\node[above] at (0.3,3) {$a$};\n'
            '\\node[below] at (0.3,0) {$b$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hai đường thẳng $a // b$ như hình vẽ. Lấy điểm $A$ thuộc $a$, điểm $B$ thuộc $b$ và điểm $C$ nằm trong khoảng giữa $a$ và $b$ '
            'sao cho góc tạo bởi tia $AC$ với tia bên trái của đường thẳng $a$ bằng $%s^\\circ$ và góc tạo bởi tia $BC$ với tia bên trái của đường thẳng $b$ bằng $%s^\\circ$. '
            'Tính số đo góc nhọn $\\widehat{ACB}$ (đơn vị: độ).'
            '%s'
            % (g1, g2, hinh_ve)
        )

        loigiai = (
            'Gọi $Ax$ là tia bên trái của đường thẳng $a$, $By$ là tia bên trái của đường thẳng $b$. Ta có $\\widehat{xAC} = %s^\\circ$ và $\\widehat{yBC} = %s^\\circ$.\\\\'
            'Kẻ tia $Cz$ nằm giữa hai tia $CA, CB$ sao cho $Cz // Ax$.\\\\'
            'Do góc kề bù với $\\widehat{xAC}$ là góc tạo bởi $AC$ với tia đối của tia $Ax$ có số đo bằng $180^\\circ - %s^\\circ = %s^\\circ$, nên theo tính chất hai đường thẳng song song (hai góc so le trong bằng nhau), ta có $\\widehat{zCA} = %s^\\circ$.\\\\'
            'Vì $a // b$ và $Cz // a$ nên $Cz // b$. Tương tự, góc kề bù với $\\widehat{yBC}$ bằng $180^\\circ - %s^\\circ = %s^\\circ$, suy ra $\\widehat{zCB} = %s^\\circ$ (hai góc so le trong).\\\\'
            'Vậy $\\widehat{ACB} = \\widehat{zCA} + \\widehat{zCB} = %s^\\circ + %s^\\circ = %s^\\circ$.'
            % (g1, g2, g1, bu1, bu1, g2, bu2, bu2, bu1, bu2, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
