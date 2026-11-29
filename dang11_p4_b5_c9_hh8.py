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


def bt_dang11_p4_b5_c9_hh8(self):
    # Dạng 11: Cực trị hình học qua tam giác đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k_m = random.choice([1, 2, 3])
        ab = 3 * k_m
        ac = 4 * k_m
        bc = 5 * k_m
        ah_str = latex(Rational(ab * ac, bc))

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,3);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (M) at (1.44,1.92);\n'
            '\\coordinate (P) at (0,1.92);\n'
            '\\coordinate (Q) at (1.44,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (M)--(P) (M)--(Q) (P)--(Q);\n'
            '\\draw[line width=1pt, dashed] (A)--(M);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\fill (P) circle (1pt) node[left] {$P$};\n'
            '\\fill (Q) circle (1pt) node[below] {$Q$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. '
            'Một điểm $M$ di chuyển trên cạnh huyền $BC$. Gọi $P$ và $Q$ lần lượt là hình chiếu vuông góc của $M$ trên $AB$ và $AC$.\\\n'
            'a) Chứng minh $PQ = AM$.\\\n'
            'b) Xác định vị trí của điểm $M$ trên cạnh $BC$ để đoạn thẳng $PQ$ có độ dài nhỏ nhất và tính giá trị nhỏ nhất đó.\n%s'
            % (ab, ac, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $P$ và $Q$ lần lượt là hình chiếu vuông góc của $M$ trên $AB$ và $AC$ nên $\\widehat{APM} = 90^\\circ$ và $\\widehat{AQM} = 90^\\circ$.\\\n'
            'Tứ giác $APMQ$ có $\\widehat{PAQ} = \\widehat{APM} = \\widehat{AQM} = 90^\\circ$ nên $APMQ$ là hình chữ nhật.\\\n'
            'Theo tính chất hình chữ nhật, hai đường chéo bằng nhau nên $PQ = AM$.\n'
            '\\item Vì $PQ = AM$ nên $PQ$ đạt giá trị nhỏ nhất khi và chỉ khi $AM$ đạt giá trị nhỏ nhất.\\\n'
            'Kẻ đường cao $AH$ của $\\Delta ABC$ ($H \\in BC$). Theo quan hệ giữa đường vuông góc và đường xiên, ta luôn có $AM \\ge AH$.\\\n'
            'Dấu bằng xảy ra khi và chỉ khi $M$ trùng với chân đường cao $H$.\\\n'
            'Áp dụng định lí Pythagore cho $\\Delta ABC$ vuông tại $A$: $BC = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$.\\\n'
            'Xét hai tam giác vuông $\\Delta AHB$ và $\\Delta CAB$ có góc $\\widehat{B}$ chung nên $\\Delta AHB \\backsim \\Delta CAB$.\\\n'
            'Suy ra $\\frac{AH}{AC} = \\frac{AB}{BC} \\Rightarrow AH = \\frac{AB \\cdot AC}{BC} = \\frac{%s \\cdot %s}{%s} = %s\\text{ cm}$.\\\n'
            'Vậy khi $M$ là hình chiếu vuông góc của $A$ trên $BC$ thì $PQ$ đạt giá trị nhỏ nhất bằng $%s\\text{ cm}$.\n'
            '\\end{enumEX}'
            % (ab, ac, bc, ab, ac, bc, ah_str, ah_str)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
