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

def bt_dang7_p4_b2_c4_hh7(self):
    # Dạng 7: Chứng minh hai góc bằng nhau qua tam giác trung gian
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab_val = random.choice([6, 7, 8, 9])
        ad_val = random.choice([2, 3, 4])
        bd_val = ab_val - ad_val
        be_val = random.choice([5, 6, 7])
        goc_abe = random.choice([25, 30, 35])

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (2.2,3.5);\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.4,0);\n'
            '\\coordinate (D) at (1.1,1.75);\n'
            '\\coordinate (E) at (3.3,1.75);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(E) (C)--(D);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[left] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$ có $AB = AC = %s\\text{ cm}$. Trên cạnh $AB$ và cạnh $AC$ lần lượt lấy hai điểm $D$ và $E$ sao cho $AD = AE = %s\\text{ cm}$, đồng thời $BE = CD = %s\\text{ cm}$. Biết $\\widehat{ABE} = %s^\\circ$.\\*
            %s
            \\begin{enumEX}[a)]{1}
            \\item Chứng minh rằng $\\Delta ABE = \\Delta ACD$, từ đó suy ra $\\widehat{ABE} = \\widehat{ACD}$.
            \\item Chứng minh rằng $BD = CE$ và $\\Delta BCD = \\Delta CBE$.
            \\item Tính số đo góc $\\widehat{ACD}$.
            \\end{enumEX}'''
            % (ab_val, ad_val, be_val, goc_abe, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta ABE$ và $\\Delta ACD$ có:\\*
            $AB = AC = %s\\text{ cm}$ (giả thiết);\\*
            $AE = AD = %s\\text{ cm}$ (giả thiết);\\*
            $BE = CD = %s\\text{ cm}$ (giả thiết).\\*
            Vậy $\\Delta ABE = \\Delta ACD$ (c.c.c).\\*
            Suy ra hai góc tương ứng bằng nhau: $\\widehat{ABE} = \\widehat{ACD}$.
            \\item Vì $D$ nằm trên cạnh $AB$ nên $BD = AB - AD = %s - %s = %s\\text{ cm}$.\\*
            Vì $E$ nằm trên cạnh $AC$ nên $CE = AC - AE = %s - %s = %s\\text{ cm}$.\\*
            Do đó $BD = CE = %s\\text{ cm}$.\\*
            Xét $\\Delta BCD$ và $\\Delta CBE$ có:\\*
            $BD = CE = %s\\text{ cm}$ (chứng minh trên);\\*
            $CD = BE = %s\\text{ cm}$ (giả thiết);\\*
            $BC$ là cạnh chung.\\*
            Vậy $\\Delta BCD = \\Delta CBE$ (c.c.c).
            \\item Theo chứng minh ở câu a, ta có $\\widehat{ACD} = \\widehat{ABE} = %s^\\circ$.
            \\end{enumEX}'''
            % (ab_val, ad_val, be_val, ab_val, ad_val, bd_val, ab_val, ad_val, bd_val, bd_val, bd_val, be_val, goc_abe)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
