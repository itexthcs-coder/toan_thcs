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

def bt_dang17_p4_b2_c4_hh7(self):
    # Dạng 17: Ứng dụng thực tế - Đo đạc thực địa và hướng đi đối xứng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab_val = random.choice([12, 15, 18, 20])
        bd_val = random.choice([10, 12, 14, 15])
        goc_bac = random.choice([50, 60, 70, 80])
        goc_bad = goc_bac // 2
        goc_abd = random.choice([100, 110, 120])
        goc_adb = 180 - goc_bad - goc_abd

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (D) at (5,0);\n'
            '\\coordinate (B) at (2.2,1.6);\n'
            '\\coordinate (C) at (2.2,-1.6);\n'
            '\\draw[line width=1pt] (A)--(B)--(D)--(C)--cycle (A)--(D);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Hai bạn An và Bình đứng ở hai vị trí $B$ và $C$ cách đều một cột cờ tại vị trí $A$ trên sân trường với khoảng cách $AB = AC = %s\\text{ m}$. Hai bạn cùng xuất phát một lúc, đi thẳng với vận tốc bằng nhau và gặp nhau tại vị trí $D$ với quãng đường đi được $BD = CD = %s\\text{ m}$ ($B$ và $C$ nằm khác phía đối với đường thẳng $AD$). Biết góc tạo bởi hai hướng nhìn ban đầu từ cột cờ $A$ tới hai bạn là $\\widehat{BAC} = %s^\\circ$ và $\\widehat{ABD} = %s^\\circ$.\\*
            %s
            \\begin{enumEX}[a)]{1}
            \\item Chứng minh rằng $\\Delta ABD = \\Delta ACD$.
            \\item Chứng minh đường thẳng nối từ cột cờ $A$ đến điểm gặp nhau $D$ là tia phân giác của góc $\\widehat{BAC}$.
            \\item Tính số đo góc $\\widehat{BDC}$ tạo bởi hai hướng đi của An và Bình khi gặp nhau tại $D$.
            \\end{enumEX}'''
            % (ab_val, bd_val, goc_bac, goc_abd, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta ABD$ và $\\Delta ACD$ có:\\*
            $AB = AC = %s\\text{ m}$ (giả thiết);\\*
            $BD = CD = %s\\text{ m}$ (giả thiết);\\*
            $AD$ là cạnh chung.\\*
            Vậy $\\Delta ABD = \\Delta ACD$ (c.c.c).
            \\item Từ $\\Delta ABD = \\Delta ACD$ (chứng minh ở câu a) suy ra hai góc tương ứng bằng nhau: $\\widehat{BAD} = \\widehat{CAD}$.\\*
            Vì $B$ và $C$ nằm khác phía đối với đường thẳng $AD$ nên tia $AD$ nằm giữa hai tia $AB$ và $AC$.\\*
            Vậy tia $AD$ là tia phân giác của góc $\\widehat{BAC}$.
            \\item Vì $AD$ là tia phân giác của góc $\\widehat{BAC}$ nên $\\widehat{BAD} = \\dfrac{\\widehat{BAC}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\*
            Xét $\\Delta ABD$ có $\\widehat{BAD} + \\widehat{ABD} + \\widehat{ADB} = 180^\\circ$, suy ra:\\*
            $\\widehat{ADB} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ$.\\*
            Vì $\\Delta ABD = \\Delta ACD$ nên $\\widehat{ADC} = \\widehat{ADB} = %s^\\circ$.\\*
            Vậy $\\widehat{BDC} = \\widehat{ADB} + \\widehat{ADC} = %s^\\circ + %s^\\circ = %s^\\circ$.
            \\end{enumEX}'''
            % (ab_val, bd_val, goc_bac, goc_bad, goc_bad, goc_abd, goc_adb, goc_adb, goc_adb, goc_adb, 2*goc_adb)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
